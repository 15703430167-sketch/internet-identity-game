export const CHAMBER_KEYS = ['chamber_calm', 'chamber_neutral', 'chamber_tense', 'chamber_fever'] as const;

export const AVATAR_KEYS = {
  radical: 'av_radical',
  conservative: 'av_conservative',
  neutral: 'av_neutral',
} as const;

export const ENDING_IMAGE_KEYS: Record<string, string> = {
  sacrifice: 'end_sacrifice',
  fallen_ally: 'end_fallen_ally',
  thermidor: 'end_thermidor',
  scapegoat: 'end_scapegoat',
  grey_buffer: 'end_grey_buffer',
};
