import type { ChamberMood } from '@/domain/types';

const chamberGradients: Record<ChamberMood, string> = {
  calm: 'linear-gradient(180deg, #1a2838 0%, var(--m3-surface-container-low) 100%)',
  neutral: 'linear-gradient(180deg, #2a2a32 0%, var(--m3-surface-container-low) 100%)',
  tense: 'linear-gradient(180deg, #3a2028 0%, var(--m3-surface-container-low) 100%)',
  fever: 'linear-gradient(180deg, #451818 0%, var(--m3-surface-container-lowest) 100%)',
};

/** Placeholder: wire to assetManifest URLs when art is ready */
const chamberImages: Partial<Record<ChamberMood, string>> = {};

const endingGradients: Record<string, string> = {
  end_sacrifice: 'linear-gradient(180deg, #4a1520 0%, var(--m3-surface) 70%)',
  end_fallen_ally: 'linear-gradient(180deg, #352018 0%, var(--m3-surface) 70%)',
  end_thermidor: 'linear-gradient(180deg, #1a2830 0%, var(--m3-surface) 70%)',
  end_scapegoat: 'linear-gradient(180deg, #3a2820 0%, var(--m3-surface) 70%)',
  end_grey_buffer: 'linear-gradient(180deg, #282830 0%, var(--m3-surface) 70%)',
};

const avatarGradients: Record<string, string> = {
  av_radical: 'linear-gradient(135deg, #5a2020 0%, #2a1010 100%)',
  av_conservative: 'linear-gradient(135deg, #2a3548 0%, #101b2c 100%)',
  av_neutral: 'linear-gradient(135deg, #3a3a38 0%, #1f201e 100%)',
};

/** Placeholder portraits — replace via assetManifest */
const avatarImages: Record<string, string | undefined> = {
  av_radical: undefined,
  av_conservative: undefined,
  av_neutral: undefined,
};

export function resolveChamberBackground(mood: ChamberMood): string {
  return chamberGradients[mood];
}

export function resolveChamberImage(mood: ChamberMood): string | undefined {
  return chamberImages[mood];
}

export function resolveEndingBackground(key: string): string {
  return endingGradients[key] ?? chamberGradients.neutral;
}

export function resolveAvatarColor(key: string): string {
  return avatarGradients[key] ?? '#3a3a38';
}

export function resolveAvatarImage(key: string): string | undefined {
  return avatarImages[key];
}
