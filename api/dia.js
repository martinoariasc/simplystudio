// Recuerda en qué fecha entró esta persona por primera vez (Martino 27/12: el precio especial es solo para la primera entrada y solo ese día).
// La fecha puesta por el servidor dura un año aunque el teléfono borre lo que guarda la página. No lleva ningún dato personal.
export default function handler(req, res) {
  const ya = /(?:^|; )ss_dia=(\d{4}-\d{1,2}-\d{1,2})/.exec(req.headers.cookie || '');
  const d = ya ? ya[1] : String((req.query && req.query.d) || '');
  if (/^\d{4}-\d{1,2}-\d{1,2}$/.test(d)) res.setHeader('Set-Cookie', `ss_dia=${d}; Max-Age=31536000; Path=/; SameSite=Lax; Secure`);
  res.setHeader('Cache-Control', 'no-store');
  return res.status(204).end();
}
