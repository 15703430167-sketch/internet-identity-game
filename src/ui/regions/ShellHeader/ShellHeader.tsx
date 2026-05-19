import type { ReactNode } from 'react';
import styles from './ShellHeader.module.css';

type Props = {
  progressLabel: string;
  statsSlot?: ReactNode;
  onMenuClick?: () => void;
};

export function ShellHeader({ progressLabel, statsSlot, onMenuClick }: Props) {
  return (
    <header className={styles.header}>
      <div className={styles.left}>
        <button
          type="button"
          className={styles.menuBtn}
          aria-label="菜单"
          onClick={onMenuClick}
        >
          <span className={styles.menuIcon} aria-hidden />
        </button>
        <h1 className={styles.title}>NATIONAL CONVENTION</h1>
      </div>
      {statsSlot ? <div className={styles.statsDesktop}>{statsSlot}</div> : null}
      <div className={styles.progress}>{progressLabel}</div>
    </header>
  );
}
