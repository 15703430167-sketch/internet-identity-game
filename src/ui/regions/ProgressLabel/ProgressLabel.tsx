import styles from './ProgressLabel.module.css';

export function ProgressLabel({ label }: { label: string }) {
  return <span className={styles.label}>{label}</span>;
}
