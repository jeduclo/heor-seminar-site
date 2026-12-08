// Dark rounded square, blue health cross, orange Kaplan–Meier-style step line (same mark as app/icon.svg).
export default function Logo({ size = 28 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 64 64" aria-hidden="true">
      <rect x="2" y="2" width="60" height="60" rx="14" fill="#111725" stroke="#263049" strokeWidth="2" />
      <path d="M26 14h12v12h12v12H38v12H26V38H14V26h12z" fill="#4f9cf9" />
      <path d="M10 18h10v8h10v8h10v8h14" fill="none" stroke="#f5a524" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
}
