// The film's one clock. 24 pictures a second, 120 beats a minute, 12 pictures a beat. Pictures, toks (the knocks of the table leg) and words all read this file.
// eski = the length a shot was drawn for: its time is stretched to the new length (film.js), the toks here are real frames of the film
const S = (scene, v, f0, f1, toks = [], o = {}) => ({ scene, v, f0, f1, tokF: toks, toks: toks.map(x => x / 24), ...o });
export const SHOTS = [
  S('kavsak', 'acilis', 0, 24), S('kavsak', 'yuksel', 24, 84), S('kavsak', 'zirve', 84, 168), S('kavsak', 'trafik', 168, 216),
  S('geri', 'geri', 216, 252),
  S('yil', 'cati', 252, 312),
  S('yil_kol', 'golge', 312, 372),
  S('yil_cicek', 'cicek', 372, 420),
  S('yil_kol', 'kollar', 420, 492),
  S('yil_balina', 'balina', 492, 576),
  S('yil_corap', 'corap', 576, 636),
  S('yil', 'dalis', 636, 696),
  S('atolye', 'fikir', 696, 732), S('atolye', 'sayfa', 732, 948), S('inan', 'hayir', 948, 1020), S('atolye', 'kagitlar', 1020, 1080, [40, 45], { eski: 72 }), S('atolye', 'etiket', 1080, 1140, [0, 22, 45]), S('atolye', 'kahve', 1140, 1272, [12, 24, 36, 44, 116, 122]), S('atolye', 'yavas', 1272, 1356, [], { eski: 72 }), S('atolye', 'fincan', 1356, 1500, [0, 6]), S('atolye', 'soru', 1500, 1560), S('atolye', 'evet', 1560, 1680, [58, 88, 97, 106]), S('atolye', 'sevinc', 1680, 1716), S('atolye', 'sevinc2', 1716, 1764), S('atolye', 'sevinc3', 1764, 1812), S('atolye', 'lamba', 1812, 1848), S('atolye', 'caydanlik', 1848, 1908, [0, 36]), S('atolye', 'fil', 1908, 1968, [24, 36, 42]), S('atolye', 'sikisik', 1968, 2016), S('atolye', 'minik', 2016, 2064, [12, 24, 36]), S('atolye', 'ikiz', 2064, 2136, [30]), S('atolye', 'hayir', 2136, 2172, [0]), S('atolye', 'sen', 2172, 2232), S('atolye', 'kose', 2232, 2316, [36, 42]), S('atolye', 'pencere', 2316, 2364, [0, 6]),
  S('safak', 'sehir', 2364, 2448, [0]),
  S('guvercin', 'tel', 2448, 2520, [20, 52]), S('guvercin', 'suru', 2520, 2568, [0]),
  S('tram', 'bekle', 2568, 2611), S('tram', 'durak', 2611, 2664, [0, 33, 39]), S('tram', 'saat', 2664, 2700, [0], { eski: 48 }), S('tram', 'icerde', 2700, 2748, [0, 12, 24, 36], { eski: 60 }), S('tram', 'viyaduk', 2748, 2820, [0, 12, 24, 36, 48, 60]),
  S('iskele', 'gurur', 2820, 2916, [0, 42, 48, 78, 84]), S('iskele', 'bak', 2916, 2964), S('iskele', 'gercek', 2964, 3084, [0, 60, 68, 75, 83, 90, 98, 105], { eski: 96 }), S('iskele', 'islak', 3084, 3144, [12, 18]), S('iskele', 'ozur', 3144, 3276),
  S('dagda', 'dag', 3276, 3468, [0, 60, 66, 108]),
  S('gunes', 'ac', 3468, 3552, [0, 12, 22, 32, 42]), S('gunes', 'sev', 3552, 3600, [0, 12, 24, 36]), S('gunes', 'bak', 3600, 3660, [0, 32]),
  S('hersey', 'gok', 3660, 3708, [0, 36, 42]), S('hersey', 'cilginlik', 3708, 4188),
  S('uzay', 'sessiz', 4188, 4224), S('uzay', 'dogus', 4224, 4308, [48]), S('uzay', 'daglar', 4308, 4344, [0]), S('uzay', 'okyanus', 4344, 4380, [0]), S('uzay', 'cadde', 4380, 4464, [0]), S('uzay', 'durak', 4464, 4560, [12, 18]),
  S('beyaz', 'bos', 4560, 4704),
  S('uzay', 'dunya', 4704, 4788),
  S('beyaz', 'uzak', 4788, 4884, [12, 18, 36, 48, 60]),
  S('uzay', 'don', 4884, 4944, [38, 45], { eski: 48 }),
  S('ev', 'donus', 4944, 5040, [0, 6]), S('ev', 'bakis', 5040, 5148, [0, 6, 60, 66]), S('ev', 'katla', 5148, 5292), S('ev', 'alta', 5292, 5388, [6, 12, 30, 36]), S('ev', 'kahve2', 5388, 5460), S('ev', 'uyan', 5460, 5616),
  S('kart', 'son', 5616, 5760, [12, 18, 36, 42])];
export const FRAMES = 5760, DELI = 3708;
// the film in parts, for the scripts that draw, join and check it
export const BOLUM = { ACILIS: [0, 216], GERI: [216, 252], YIL: [252, 372], CICEK: [372, 492], BALINA: [492, 576], CORAP: [576, 636], DALIS: [636, 696], ATOLYE: [696, 2364], SAFAK: [2364, 2448], GUVERCIN: [2448, 2568], TRAM: [2568, 2820], ISKELE: [2820, 3276], DAG: [3276, 3468], GUNES: [3468, 3660], GOK: [3660, 3708], CILGINLIK: [3708, 4188], UZAY: [4188, 4560], BOS: [4560, 4704], DUNYA: [4704, 4788], UZAK: [4788, 4884], DON: [4884, 4944], EV: [4944, 5616], KART: [5616, 5760] };
// the lines she says, [name, film frame, gain]: her mouth reads them (agiz.js)
export const WOMAN = [['W1-w34', 1186, 0], ['K21', 1526, 0], ['K22', 1562, 0], ['K23', 1690, 0], ['K24', 1714, 2], ['K25', 1766, 2], ['K26', 1807, 0], ['K27', 1836, 1], ['K28', 1862, 1], ['K05', 1896, 2], ['K06', 1969, 0], ['K07', 1993, 0], ['K08', 2136, 0], ['K09', 2176, 2], ['C01', 2916, -3], ['C02', 3222, 0], ['K10', 5548, 0], ['K11', 5568, 0]];
