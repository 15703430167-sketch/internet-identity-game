import type { ChoiceId } from '@/domain/types';
import {
  resolveAvatarColor,
  resolveAvatarImage,
} from '@/ui/registries/assetRegistry';
import type { ChoiceVM } from '@/ui/adapters/mapStepToShellVM';
import styles from './ChoiceStack.module.css';

type Props = {
  choices: ChoiceVM[];
  locked: boolean;
  onPick: (id: ChoiceId) => void;
};

/** 英文派系标签（与 HTML mockup 一致）；选项主文案来自 content */
const FACTION: Record<ChoiceId, { tag: string; tagClass: string }> = {
  agree: { tag: 'RADICAL-LEFT', tagClass: 'tagRadical' },
  oppose: { tag: 'CONSERVATIVE-RIGHT', tagClass: 'tagConservative' },
  abstain: { tag: 'NEUTRAL-CENTER', tagClass: 'tagNeutral' },
};

export function ChoiceStack({ choices, locked, onPick }: Props) {
  return (
    <div className={styles.stack}>
      {choices.map((c) => {
        const imageUrl = resolveAvatarImage(c.avatarKey);
        const faction = FACTION[c.id];

        return (
          <button
            key={c.id}
            type="button"
            className={`${styles.choice} ${styles[c.id]}`}
            disabled={locked}
            onClick={() => onPick(c.id)}
          >
            <span className={styles.hoverBar} aria-hidden />
            <span className={styles.avatarWrap}>
              <span
                className={styles.avatar}
                style={
                  imageUrl
                    ? undefined
                    : { background: resolveAvatarColor(c.avatarKey) }
                }
              >
                {imageUrl && <img src={imageUrl} alt="" className={styles.avatarImg} />}
              </span>
              <span className={styles.avatarBadge} data-choice={c.id} aria-hidden />
            </span>
            <span className={styles.text}>
              <span className={`${styles.faction} ${styles[faction.tagClass]}`}>
                {faction.tag}
              </span>
              <span className={styles.headline}>{c.label}</span>
            </span>
          </button>
        );
      })}
    </div>
  );
}
