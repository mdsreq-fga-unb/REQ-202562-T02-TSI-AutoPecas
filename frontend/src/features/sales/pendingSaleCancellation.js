import { apiBaseUrl } from '../../services/api.js';

const storageKey = `tsi:sale-cancellation:v1:${apiBaseUrl}`;
const uuid = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;

export function readPendingCancellation() {
  try {
    const pending = JSON.parse(localStorage.getItem(storageKey));
    const sale = pending?.sale;
    if (
      typeof pending?.key !== 'string' ||
      !uuid.test(pending.key) ||
      typeof sale?.id !== 'string' ||
      !Number.isFinite(Date.parse(sale.created_at)) ||
      !Array.isArray(sale.items) ||
      !sale.items.length ||
      !sale.items.every(
        (part) =>
          typeof part?.part_id === 'string' &&
          typeof part.name === 'string' &&
          typeof part.manufacturer_code === 'string' &&
          Number.isSafeInteger(part.quantity) &&
          part.quantity > 0,
      )
    ) {
      return null;
    }
    return pending;
  } catch {
    return null;
  }
}

export function preserveCancellation(sale, key) {
  const previous = readPendingCancellation();
  if (previous && previous.key !== key)
    throw new Error('Há outro cancelamento pendente. Recarregue a página para recuperá-lo.');
  try {
    localStorage.setItem(storageKey, JSON.stringify({ sale, key }));
  } catch {
    throw new Error(
      'Não foi possível preservar o cancelamento. Permita o armazenamento no navegador e tente novamente.',
    );
  }
}

export function clearPendingCancellation(key) {
  try {
    if (readPendingCancellation()?.key === key) localStorage.removeItem(storageKey);
  } catch {
    // O servidor pode confirmar novamente a mesma tentativa sem alterar o estoque.
  }
}
