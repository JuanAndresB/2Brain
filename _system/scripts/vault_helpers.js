/**
 * Portable vault helpers for Templater and QuickAdd scripts (macOS + Windows).
 * Exposes: sanitizeFilename, pickMoc, pickArea
 */

const FORBIDDEN_CHARS_RE = /[?*"<>|\\/]/g;
const WINDOWS_RESERVED_RE = /^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/i;
const DEFAULT_MOC = "[[MOC - Indice General]]";

/**
 * Sanitize a note filename for macOS + Windows compatibility.
 * Replaces ":" with " - ", strips forbidden characters, and trims trailing dots/spaces.
 * @param {string} name
 * @returns {string}
 */
function sanitizeFilename(name) {
  if (typeof name !== "string") {
    return "";
  }

  let cleaned = name
    .replace(/:/g, " - ")
    .replace(FORBIDDEN_CHARS_RE, " ")
    .replace(/\s+/g, " ")
    .trim()
    .replace(/[. ]+$/g, "")
    .trim();

  if (WINDOWS_RESERVED_RE.test(cleaned)) {
    cleaned = `${cleaned} - nota`;
  }

  return cleaned;
}

/**
 * Collect markdown notes matching a folder prefix or frontmatter type.
 * @param {any} obsidianApp
 * @param {string} folderPrefix
 * @param {string} frontmatterType
 * @param {(file: any) => boolean} [extraMatcher]
 * @returns {any[]}
 */
function collectNotes(obsidianApp, folderPrefix, frontmatterType, extraMatcher) {
  if (!obsidianApp?.vault) {
    return [];
  }

  return obsidianApp.vault
    .getMarkdownFiles()
    .filter((file) => {
      const fm = obsidianApp.metadataCache?.getFileCache(file)?.frontmatter;
      if (fm?.type === frontmatterType) {
        return true;
      }
      if (file.path.startsWith(folderPrefix)) {
        return extraMatcher ? extraMatcher(file) : true;
      }
      return false;
    })
    .sort((a, b) => a.basename.localeCompare(b.basename, "es", { sensitivity: "base" }));
}

/**
 * Open a Templater fuzzy suggester to pick a MOC from 30 Atlas/.
 * @param {any} tp Templater object
 * @returns {Promise<string | null>} Wikilink such as "[[MOC - Indice General]]" or null if cancelled
 */
async function pickMoc(tp) {
  const obsidianApp = tp?.app ?? (typeof app !== "undefined" ? app : null);
  const mocs = collectNotes(
    obsidianApp,
    "30 Atlas/",
    "moc",
    (file) => file.basename.startsWith("MOC - ")
  );

  const labels = mocs.map((f) => f.basename);
  const values = mocs.map((f) => `[[${f.basename}]]`);

  if (!values.includes(DEFAULT_MOC)) {
    labels.unshift("MOC - Indice General");
    values.unshift(DEFAULT_MOC);
  }

  return await tp.system.suggester(labels, values, false, "Selecciona un MOC");
}

/**
 * Open a Templater fuzzy suggester to pick an Area from 20 Areas/.
 * @param {any} tp Templater object
 * @returns {Promise<string | null>} Wikilink such as "[[Area - Carrera]]" or null if cancelled
 */
async function pickArea(tp) {
  const obsidianApp = tp?.app ?? (typeof app !== "undefined" ? app : null);
  const areas = collectNotes(obsidianApp, "20 Areas/", "area");

  if (areas.length === 0) {
    return null;
  }

  const labels = areas.map((f) => f.basename);
  const values = areas.map((f) => `[[${f.basename}]]`);

  return await tp.system.suggester(labels, values, false, "Selecciona un Area");
}

module.exports = {
  sanitizeFilename,
  pickMoc,
  pickArea,
};
