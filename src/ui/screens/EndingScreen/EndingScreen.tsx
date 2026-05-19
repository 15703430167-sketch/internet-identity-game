import { Button } from '@/ui/primitives/Button/Button';
import { ScreenFrame } from '@/ui/layout/ScreenFrame';
import { resolveEndingBackground } from '@/ui/registries/assetRegistry';
import type { EndingVM } from '@/ui/adapters/mapEndingToEndingVM';
import styles from './EndingScreen.module.css';

type Props = {
  vm: EndingVM;
  onReplay: () => void;
  onHome: () => void;
};

export function EndingScreen({ vm, onReplay, onHome }: Props) {
  const bg = resolveEndingBackground(vm.imageKey);

  return (
    <ScreenFrame className={styles.screen}>
      <div className={styles.hero} style={{ background: bg }} />
      <div className={styles.content}>
        <h1 className={styles.title}>{vm.title}</h1>
        <div className={styles.body}>
          {vm.body.map((p, i) => (
            <p key={i}>{p}</p>
          ))}
        </div>
      </div>
      <footer className={styles.footer}>
        <Button variant="primary" fullWidth onClick={onReplay}>
          再玩一次
        </Button>
        <Button variant="secondary" fullWidth onClick={onHome}>
          回首页
        </Button>
      </footer>
    </ScreenFrame>
  );
}
