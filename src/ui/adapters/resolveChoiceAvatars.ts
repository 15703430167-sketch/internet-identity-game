import type { BillStance, ChoiceId } from '@/domain/types';
import { AVATAR_KEYS } from '@/content/catalogs/assetManifest';

const TABLE: Record<BillStance, Record<ChoiceId, string>> = {
  terror: {
    agree: AVATAR_KEYS.radical,
    oppose: AVATAR_KEYS.conservative,
    abstain: AVATAR_KEYS.neutral,
  },
  order: {
    agree: AVATAR_KEYS.conservative,
    oppose: AVATAR_KEYS.radical,
    abstain: AVATAR_KEYS.neutral,
  },
};

export function avatarKeyForChoice(
  billStance: BillStance | undefined,
  choice: ChoiceId
): string {
  if (!billStance) return AVATAR_KEYS.neutral;
  return TABLE[billStance][choice];
}
