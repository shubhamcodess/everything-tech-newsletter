// Every behaviour on the site. Each module enhances markup the templates
// already rendered, and does nothing on pages that don't have its element.
import { initTheme } from "./theme.js";
import { initAppBar } from "./appbar.js";
import { initToTop } from "./fab.js";
import { initDetails } from "./details.js";
import { initEdition } from "./edition.js";
import { initLists } from "./lists.js";
import { initReader } from "./reader.js";
import { initPrint } from "./print.js";
import { initArchive } from "./archive.js";
import { initPreview } from "./preview.js";
import { initCharts } from "./chart.js";
import { initJumpNav } from "./jumpnav.js";
import { initSinceVisit } from "./since.js";

initTheme();
initAppBar();
initToTop();
initDetails();
initReader();
initPrint();
initEdition();
initLists();
initArchive();
initPreview();
initCharts();
initJumpNav();
initSinceVisit();
