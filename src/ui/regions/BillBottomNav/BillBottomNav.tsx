import styles from './BillBottomNav.module.css';

type Tab = 'vote' | 'agenda' | 'records';

type Props = {
  active?: Tab;
  onAgenda?: () => void;
  onRecords?: () => void;
};

/** MVP 占位：仅 Vote 可用，Agenda/Records 无路由 */
export function BillBottomNav({ active = 'vote', onAgenda, onRecords }: Props) {
  return (
    <nav className={styles.nav} aria-label="议案导航">
      <div className={`${styles.tab} ${active === 'vote' ? styles.active : ''}`}>
        <span className={`${styles.icon} ${styles.iconVote}`} aria-hidden />
        <span className={styles.label}>Vote</span>
      </div>
      <button
        type="button"
        className={`${styles.tab} ${styles.tabBtn}`}
        onClick={onAgenda}
        disabled={!onAgenda}
        aria-label="议程（即将开放）"
      >
        <span className={`${styles.icon} ${styles.iconAgenda}`} aria-hidden />
        <span className={styles.label}>Agenda</span>
      </button>
      <button
        type="button"
        className={`${styles.tab} ${styles.tabBtn}`}
        onClick={onRecords}
        disabled={!onRecords}
        aria-label="记录（即将开放）"
      >
        <span className={`${styles.icon} ${styles.iconRecords}`} aria-hidden />
        <span className={styles.label}>Records</span>
      </button>
    </nav>
  );
}
