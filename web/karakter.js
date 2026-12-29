// karakter.js — aturan campur alfa untuk partikel dan kartu tokoh.
import * as T from './lib/three.module.js';
export const campurAlpha = { transparent: true, blending: T.CustomBlending, blendSrc: T.SrcAlphaFactor, blendDst: T.OneMinusSrcAlphaFactor };
export const TEMBUS = { ...campurAlpha, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor };        // partikel: tidak mengubah topeng karakter
