import type { ReactNode } from 'react';
import styles from './GameShellLayout.module.css';

type Variant = 'default' | 'finale';

type Props = {
  header: ReactNode;
  hero: ReactNode;
  body: ReactNode;
  vote: ReactNode;
  bottomNav?: ReactNode;
  variant?: Variant;
};

/**
 * 竖屏 PWA：主文滚动区 + 投票区固定在底栏导航之上；
 * 桌面 mockup 三卡横排，此处 vote 区为纵向堆叠。
 */
export function GameShellLayout({
  header,
  hero,
  body,
  vote,
  bottomNav,
  variant = 'default',
}: Props) {
  return (
    <div className={styles.shell} data-variant={variant}>
      {header}
      <div className={styles.scroll}>
        <section className={styles.hero}>{hero}</section>
        <section className={styles.body}>{body}</section>
      </div>
      <section className={styles.vote} aria-label="表决">
        {vote}
      </section>
      {bottomNav}
    </div>
  );
}
