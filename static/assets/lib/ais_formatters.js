export function fmtCoord(value) {
  if (value === null || value === undefined) return "—";
  return Number(value).toFixed(5);
}

export function fmtKnots(value) {
  if (value === null || value === undefined) return "—";
  return `${Number(value).toFixed(1)} 节`;
}

export function fmtDeg(value) {
  if (value === null || value === undefined) return "—";
  return `${Number(value).toFixed(1)}°`;
}

export function shortHex(hex, n = 16) {
  if (!hex) return "";
  return hex.length > n ? `${hex.slice(0, n)}…` : hex;
}