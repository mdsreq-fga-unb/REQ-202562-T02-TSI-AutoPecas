from copy import deepcopy
from html.parser import HTMLParser
import importlib.util
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import unittest

from scripts.backlog import BacklogError, merge, read_base, validate_base
from scripts.backlog_render import render_catalog
from scripts.traceability_render import render_tree


class TreeLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stories = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("data-tree-us"):
            self.stories.append(attrs["data-tree-us"])
        if tag == "a":
            self.links.append(attrs.get("href"))


class TraceabilityTests(unittest.TestCase):
    def test_text_tree_contains_exact_mvp_and_complete_origin_links(self):
        base = read_base()
        html = render_tree(base)
        parser = TreeLinks()
        parser.feed(html)
        expected = [s["us"] for s in base["stories"] if s["delivery"] == "MVP"]
        self.assertEqual(parser.stories, expected)
        self.assertEqual(len(expected), 12)
        self.assertNotIn("US13", parser.stories)
        self.assertNotIn("US14", parser.stories)
        for story in (s for s in base["stories"] if s["delivery"] == "MVP"):
            for target in (
                "../solucao-e-caracteristicas/#oe" + story["oe"],
                "../solucao-e-caracteristicas/#" + story["cp"].lower(),
                "../requisitos-de-software/#" + story["epic"].lower(),
                "../requisitos-de-software/#" + story["id"].lower(),
                "../requisitos-de-software/#" + story["us"].lower(),
            ):
                self.assertIn(target, parser.links)
        self.assertIn("RNF04", html)
        self.assertIn('href="../requisitos-de-software/#rnf04">Transversal</a>', html)
        self.assertNotIn("CP a definir", html)
        self.assertNotIn("<script", html)
        self.assertNotIn("<iframe", html)


    def test_catalog_distinguishes_transversal_rnf_and_pending_origin(self):
        base = read_base()
        html = render_catalog(merge(base), None)
        self.assertIn("Requisitos transversais {#rnfs-transversais}", html)
        self.assertIn("O mesmo limite de resposta vale para consultas", html)
        self.assertNotIn("CP a definir", html)

        rnf = next(row for row in base["non_functional"] if row["id"] == "RNF04")
        rnf.pop("transversal_reason")
        html = render_catalog(merge(base), None)
        self.assertIn("CP a definir", html)
        self.assertNotIn("Requisitos transversais", html)

    def test_transversal_origin_requires_reason_without_specific_cp(self):
        base = read_base()
        rnf = next(row for row in base["non_functional"] if row["id"] == "RNF04")
        for cp, reason in (("CP1", "Transversal"), (None, " ")):
            with self.subTest(cp=cp, reason=reason):
                rnf.update(cp=cp, transversal_reason=reason)
                with self.assertRaisesRegex(BacklogError, "Origem transversal inválida"):
                    validate_base(base)

    def test_tree_tracks_changes_in_source_and_escapes_names(self):
        base = deepcopy(read_base())
        base["stories"][0]["delivery"] = "Condicionado"
        base["stories"][1]["name"] = '<script>alert("nome")</script>'
        parser = TreeLinks()
        html = render_tree(base)
        parser.feed(html)
        self.assertEqual(len(parser.stories), 11)
        self.assertNotIn("US01", parser.stories)
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script>", html)

    def test_hook_replaces_only_target_page_and_requires_one_marker(self):
        path = Path(__file__).resolve().parents[1] / "hooks/traceability.py"
        spec = importlib.util.spec_from_file_location("test_traceability_hook", path)
        hook = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hook)
        page = SimpleNamespace(file=SimpleNamespace(src_uri="visao-produto/rastreabilidade.md"))
        marker = "<!-- RASTREABILIDADE:ARVORE -->"
        with patch.object(hook, "read_base", return_value=read_base()):
            result = hook.on_page_markdown(marker, page, None, None)
            self.assertNotIn(marker, result)
            self.assertIn("US01", result)
            for invalid in ("", marker + marker):
                with self.assertRaises(ValueError):
                    hook.on_page_markdown(invalid, page, None, None)
        other = SimpleNamespace(file=SimpleNamespace(src_uri="index.md"))
        self.assertEqual(hook.on_page_markdown(marker, other, None, None), marker)


if __name__ == "__main__":
    unittest.main()
