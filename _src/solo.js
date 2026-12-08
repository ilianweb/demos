// Visuels Instagram : monte le moteur de particules sur chaque canvas[data-morph] de la page.
import { mount } from './morph.js';
document.querySelectorAll('canvas[data-morph]').forEach(mount);
