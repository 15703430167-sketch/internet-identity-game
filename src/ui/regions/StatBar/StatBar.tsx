import type { Stats } from '@/domain/types';
import styles from './StatBar.module.css';

const ITEMS: (keyof Stats)[] = ['R', 'O', 'K', 'W'];

export function StatBar({ stats }: { stats: Stats }) {
  return (
    <div className={styles.bar} role="group" aria-label="属性">
      {ITEMS.map((key) => (
        <div key={key} className={styles.item} data-stat={key}>
          <span className={styles.boxLabel}>{key}</span>
          <span className={styles.value}>{stats[key]}</span>
        </div>
      ))}
    </div>
  );
}
