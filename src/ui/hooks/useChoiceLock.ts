import { useCallback, useRef, useState } from 'react';

const DEFAULT_MS = 500;

export function useChoiceLock(ms = DEFAULT_MS) {
  const [locked, setLocked] = useState(false);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  const withLock = useCallback(
    async (fn: () => void | Promise<void>) => {
      if (locked) return;
      setLocked(true);
      try {
        await fn();
      } finally {
        if (timer.current) clearTimeout(timer.current);
        timer.current = setTimeout(() => setLocked(false), ms);
      }
    },
    [locked, ms]
  );

  return { locked, withLock };
}
