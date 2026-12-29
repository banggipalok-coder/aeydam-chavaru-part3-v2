// jalur.js — lintasan motor Kepala Dusun dari jalan kampung ke pangkal dermaga (dipakai benda 3D, lampu, dan jalan tanah di daratan).
import { klem } from './util.js';
export const jalurMotor = u => { u = klem(u); const P = [[-17, 34], [-9, 25], [-1.5, 19], [.25, 10.62]], v = 1 - u, f = i => v * v * v * P[0][i] + 3 * v * v * u * P[1][i] + 3 * v * u * u * P[2][i] + u * u * u * P[3][i], g = i => 3 * (v * v * (P[1][i] - P[0][i]) + 2 * v * u * (P[2][i] - P[1][i]) + u * u * (P[3][i] - P[2][i])); return { x: f(0), z: f(1), ry: Math.atan2(g(0), g(1)) }; };
