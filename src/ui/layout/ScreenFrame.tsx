import type { ReactNode } from 'react';
import { SafeArea } from '../primitives/SafeArea/SafeArea';
import styles from './ScreenFrame.module.css';

export function ScreenFrame({ children, className = '' }: { children: ReactNode; className?: string }) {
  return (
    <SafeArea>
      <div className={`${styles.frame} ${className}`}>{children}</div>
    </SafeArea>
  );
}
