import type { BillTag } from '@/content/types';
import styles from './BillPanel.module.css';

type Props = {
  title: string;
  body: string[];
  decretId?: string;
  tags?: BillTag[];
};

export function BillPanel({ title, body, decretId, tags }: Props) {
  const [lead, ...rest] = body;
  const decretLine = decretId ? `CONVENTION DECREE #${decretId}` : undefined;

  return (
    <article className={styles.article}>
      <div className={styles.corner} aria-hidden />
      <header className={styles.header}>
        {decretLine && <span className={styles.decretMeta}>{decretLine}</span>}
        <h2 className={styles.title}>{title}</h2>
        {tags && tags.length > 0 && (
          <div className={styles.tags}>
            {tags.map((tag) => (
              <span key={tag.label} className={`${styles.tag} ${styles[`tag_${tag.variant}`]}`}>
                {tag.label}
              </span>
            ))}
          </div>
        )}
      </header>
      <section className={styles.content}>
        {lead && <p className={styles.lead}>{lead}</p>}
        {rest.map((p, i) => (
          <p key={i} className={styles.quote}>
            {p}
          </p>
        ))}
      </section>
    </article>
  );
}
