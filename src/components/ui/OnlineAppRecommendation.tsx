import React, { useState } from 'react';
import { Download, ArrowRight, X, ShieldCheck } from 'lucide-react';

export interface OnlineAppRecommendationProps {
  className?: string;
  variant?: 'card' | 'inline' | 'banner';
}

/**
 * Detects whether the app is running in Online Mode (via web browser).
 */
export function isOnlineModeActive(): boolean {
  if (typeof window === 'undefined') return false;
  // Desktop Electron environment is strictly offline
  if (
    Boolean((window as unknown as { electronAPI?: unknown })?.electronAPI) ||
    window.location.protocol === 'file:' ||
    navigator.userAgent.includes('Electron')
  ) {
    return false;
  }
  const params = new URLSearchParams(window.location.search);
  const hash = window.location.hash.replace('#', '').trim();
  const rawTool = params.get('tool') || (hash && !hash.startsWith('/') ? hash : null);
  const rawMode = params.get('mode');

  return (
    rawMode === 'online' ||
    params.has('online') ||
    Boolean(rawTool) ||
    (window.location.protocol !== 'file:' && window.location.pathname.includes('/app')) ||
    window.location.hostname.endsWith('github.io')
  );
}

export const OnlineAppRecommendation: React.FC<OnlineAppRecommendationProps> = ({
  className = '',
}) => {
  const [isDismissed, setIsDismissed] = useState<boolean>(() => {
    try {
      return sessionStorage.getItem('pw_dismiss_app_rec') === 'true';
    } catch {
      return false;
    }
  });

  const isOnline = isOnlineModeActive();

  if (!isOnline || isDismissed) {
    return null;
  }

  const handleDismiss = () => {
    setIsDismissed(true);
    try {
      sessionStorage.setItem('pw_dismiss_app_rec', 'true');
    } catch {
      // ignore
    }
  };

  const downloadUrl =
    typeof window !== 'undefined' &&
    window.location.port === '5173' &&
    !window.location.pathname.includes('/app')
      ? '/website/index.html#download'
      : '../#download';

  return (
    <div
      role="complementary"
      aria-label="Download Paperweight app recommendation"
      className={`rounded-sheet border border-surface-border bg-surface-panel p-4 sm:p-5 shadow-sm transition-all duration-fast relative overflow-hidden animate-in fade-in slide-in-from-bottom-2 ${className}`}
    >
      {/* Decorative accent highlight bar */}
      <div className="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-accent via-accent-hover to-accent" />

      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 pt-1">
        <div className="flex items-start gap-3.5 min-w-0">
          <div className="w-10 h-10 rounded-control bg-accent/15 border border-accent/25 flex items-center justify-center shrink-0 mt-0.5 sm:mt-0">
            <Download className="w-5 h-5 text-accent-contrast" />
          </div>

          <div className="space-y-1 min-w-0">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="text-xs sm:text-sm font-bold text-text-main">
                Get Paperweight for Windows &amp; Android
              </span>
              <span className="inline-flex items-center gap-1 text-[11px] font-mono font-medium text-status-success bg-status-success-bg px-2 py-0.5 rounded-full border border-status-success-border">
                <ShieldCheck className="w-3 h-3" />
                100% Offline
              </span>
            </div>
            <p className="text-xs text-text-muted leading-relaxed">
              Processed on your device. Want zero file limits, camera document scanning, and faster batch speeds? Download the standalone app.
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2 shrink-0 self-end sm:self-center w-full sm:w-auto justify-end">
          <a
            href={downloadUrl}
            className="inline-flex items-center justify-center gap-1.5 h-9 px-4 rounded-control bg-accent text-accent-contrast hover:bg-accent-hover text-xs font-semibold shadow-xs transition-colors cursor-pointer w-full sm:w-auto"
          >
            <span>Download Free App</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </a>
          <button
            type="button"
            onClick={handleDismiss}
            className="p-2 rounded-control text-text-muted hover:text-text-main hover:bg-surface-subtle transition-colors shrink-0 cursor-pointer"
            aria-label="Dismiss recommendation"
            title="Dismiss"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};
