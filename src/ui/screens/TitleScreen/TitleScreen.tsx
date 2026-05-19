import { Link } from 'react-router-dom';
import { Button } from '@/ui/primitives/Button/Button';
import { ScreenFrame } from '@/ui/layout/ScreenFrame';
import styles from './TitleScreen.module.css';

type Props = {
  onStart: () => void;
};

export function TitleScreen({ onStart }: Props) {
  return (
    <ScreenFrame className={styles.screen}>
      <Link to="/settings" className={styles.settings} aria-label="设置">
        ⚙
      </Link>
      <div className={styles.center}>
        <p className={styles.decor}>CONVENTION NATIONALE</p>
        <h1 className={styles.title}>国民公会议员</h1>
        <p className={styles.subtitle}>恐怖年代的一次表决</p>
        <Button variant="primary" fullWidth onClick={onStart}>
          开始
        </Button>
      </div>
    </ScreenFrame>
  );
}
