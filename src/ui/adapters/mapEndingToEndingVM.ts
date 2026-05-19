import type { EndingId } from '@/domain/types';
import { ENDING_CATALOG } from '@/content/catalogs/endingCatalog';

export type EndingVM = {
  endingId: EndingId;
  title: string;
  body: string[];
  imageKey: string;
};

export function mapEndingToEndingVM(endingId: EndingId): EndingVM {
  const entry = ENDING_CATALOG[endingId];
  return {
    endingId,
    title: entry.title,
    body: entry.body,
    imageKey: entry.imageKey,
  };
}
