import { useEffect, useState } from 'react';
import type { ChamberMood } from '@/domain/types';
import {
  resolveChamberBackground,
  resolveChamberImage,
} from '@/ui/registries/assetRegistry';
import styles from './ChamberHero.module.css';

type Props = {
  mood: ChamberMood;
  kLevel: 'normal' | 'high';
};

export function ChamberHero({ mood, kLevel }: Props) {
  const [displayMood, setDisplayMood] = useState(mood);
  const [fade, setFade] = useState(true);

  useEffect(() => {
    if (mood === displayMood) return;
    setFade(false);
    const t = window.setTimeout(() => {
      setDisplayMood(mood);
      setFade(true);
    }, 200);
    return () => window.clearTimeout(t);
  }, [mood, displayMood]);

  const bg = resolveChamberBackground(displayMood);
  const imageUrl = resolveChamberImage(displayMood);

  return (
    <div
      className={styles.frame}
      style={{ background: bg, opacity: fade ? 1 : 0 }}
      aria-hidden
    >
      {imageUrl ? (
        <img className={styles.image} src={imageUrl} alt="" />
      ) : (
        <div className={styles.placeholder} />
      )}
      <div className={styles.gradientTop} />
      <div className={styles.silhouette} />
      <div className={styles.badge}>
        <span className={styles.badgeDot} />
        <span className={styles.badgeText}>SESSION IN PROGRESS</span>
      </div>
      {kLevel === 'high' && <div className={styles.vignette} />}
      {kLevel === 'high' && <div className={styles.grain} />}
    </div>
  );
}
