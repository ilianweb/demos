// Vitrine : le moteur commun avec les formes de la vitrine (voir morph.js et shapes.js).
import { mount } from './morph.js';
const c = document.querySelector('canvas[data-story]');
if (c) mount(c);
