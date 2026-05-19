import type { ReactNode } from 'react';
import styles from './SafeArea.module.css';

export function SafeArea({ children, className = '' }: { children: ReactNode; className?: string }) {
  return <div className={`${styles.safe} ${className}`}>{children}</div>;
}
