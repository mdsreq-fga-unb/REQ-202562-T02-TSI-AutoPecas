import { useEffect, useRef, useState } from 'react';
import { cancelSale } from '../../services/sales.js';
import {
  clearPendingCancellation,
  preserveCancellation,
  readPendingCancellation,
} from './pendingSaleCancellation.js';

export default function useSaleCancellation(sale, { onSuccess, onAlreadyCancelled }) {
  const [isSaving, setIsSaving] = useState(false);
  const [pending] = useState(() => {
    const saved = readPendingCancellation();
    return saved?.sale.id === sale.id ? saved : null;
  });
  const [error, setError] = useState(
    pending
      ? { message: 'O cancelamento ainda não foi confirmado. Tente novamente.', isUncertain: true }
      : null,
  );
  const attemptKey = useRef(pending?.key ?? null);
  const isInFlight = useRef(false);
  const isLocked = isSaving || Boolean(error?.isUncertain);

  useEffect(() => {
    if (!isLocked) return;
    const warnBeforeUnload = (event) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', warnBeforeUnload);
    return () => window.removeEventListener('beforeunload', warnBeforeUnload);
  }, [isLocked]);

  async function submit() {
    if (isInFlight.current) return;
    const key = attemptKey.current ?? crypto.randomUUID();
    try {
      preserveCancellation(sale, key);
    } catch (failure) {
      setError({ message: failure.message, isUncertain: Boolean(error?.isUncertain) });
      return;
    }
    attemptKey.current = key;
    isInFlight.current = true;
    setIsSaving(true);
    setError(null);
    try {
      const result = await cancelSale(sale, key);
      clearPendingCancellation(key);
      onSuccess(result);
    } catch (failure) {
      if (!failure.isUncertain) {
        clearPendingCancellation(key);
        attemptKey.current = null;
      }
      if (failure.status === 409 && !failure.isUncertain) onAlreadyCancelled(failure.message);
      else setError(failure);
    } finally {
      isInFlight.current = false;
      setIsSaving(false);
    }
  }

  return { isSaving, isLocked, error, submit };
}
