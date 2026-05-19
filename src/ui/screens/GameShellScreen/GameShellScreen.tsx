import type { ChoiceId } from '@/domain/types';
import { GameShellLayout } from '@/ui/layout/GameShellLayout';
import { StatBar } from '@/ui/regions/StatBar/StatBar';
import { ShellHeader } from '@/ui/regions/ShellHeader/ShellHeader';
import { BillBottomNav } from '@/ui/regions/BillBottomNav/BillBottomNav';
import { ChamberHero } from '@/ui/regions/ChamberHero/ChamberHero';
import { BillPanel } from '@/ui/regions/BillPanel/BillPanel';
import { ChoiceStack } from '@/ui/regions/ChoiceStack/ChoiceStack';
import { useChoiceLock } from '@/ui/hooks/useChoiceLock';
import type { ShellVM } from '@/ui/adapters/mapStepToShellVM';

type Props = {
  vm: ShellVM;
  variant?: 'default' | 'finale';
  onPick: (choice: ChoiceId) => void;
};

export function GameShellScreen({ vm, variant = 'default', onPick }: Props) {
  const { locked, withLock } = useChoiceLock();
  const showBillChrome = vm.isBillStep;

  return (
    <GameShellLayout
      variant={variant}
      header={
        <ShellHeader
          progressLabel={vm.progress.label}
          statsSlot={<StatBar stats={vm.stats} />}
        />
      }
      hero={<ChamberHero mood={vm.chamberMood} kLevel={vm.kLevel} />}
      body={
        <BillPanel
          title={vm.title}
          body={vm.body}
          decretId={showBillChrome ? vm.decretId : undefined}
          tags={showBillChrome ? vm.tags : undefined}
        />
      }
      vote={
        <ChoiceStack
          choices={vm.choices}
          locked={locked}
          onPick={(id) => withLock(() => onPick(id))}
        />
      }
      bottomNav={<BillBottomNav />}
    />
  );
}
