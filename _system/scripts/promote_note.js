/**
 * Promote the active note from 00 Inbox/ or 90 Agent-Inbox/ to 30 Atlas/ or 10 Projects/.
 * Compatible with both QuickAdd Macro UserScript (params) and Templater (tp).
 */

const SOURCE_PREFIXES = ["00 Inbox/", "90 Agent-Inbox/"];
const FORBIDDEN_CHARS_RE = /[?*"<>|\\/]/g;
const WINDOWS_RESERVED_RE = /^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/i;
const DATE_PREFIX_RE = /^\d{4}-\d{2}-\d{2}\s*-\s*/;
const DEFAULT_MOC = "[[MOC - Indice General]]";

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

function getTodayIso() {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, "0");
  const d = String(now.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

function notify(obsidianMod, message) {
  if (obsidianMod?.Notice) {
    new obsidianMod.Notice(message);
  } else if (typeof Notice !== "undefined") {
    new Notice(message);
  }
}

function listCandidateNotes(obsidianApp, folderPrefix, frontmatterType, extraMatcher) {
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

function hasCaseInsensitiveCollision(obsidianApp, targetPath, currentPath) {
  const targetLower = targetPath.toLowerCase();
  const currentLower = currentPath.toLowerCase();
  if (targetLower === currentLower) {
    return false;
  }
  return obsidianApp.vault
    .getAllLoadedFiles()
    .some((file) => file.path.toLowerCase() === targetLower);
}

function appendUniqueLink(existing, link) {
  const list = Array.isArray(existing)
    ? existing.filter((item) => typeof item === "string" && item.trim() !== "")
    : typeof existing === "string" && existing.trim() !== ""
      ? [existing.trim()]
      : [];

  if (link && !list.includes(link)) {
    list.push(link);
  }
  return list;
}

module.exports = async function promoteNote(params) {
  const isQuickAdd = Boolean(params?.quickAddApi);
  const obsidianApp = params?.app ?? (typeof app !== "undefined" ? app : null);
  const obsidianMod = params?.obsidian ?? null;

  if (!obsidianApp) {
    throw new Error("Obsidian app instance is not available.");
  }

  const suggester = isQuickAdd
    ? (labels, values) => params.quickAddApi.suggester(labels, values)
    : (labels, values, placeholder) => params.system.suggester(labels, values, false, placeholder);

  const inputPrompt = isQuickAdd
    ? (header, placeholder, value) => params.quickAddApi.inputPrompt(header, placeholder, value)
    : (header, _placeholder, value) => params.system.prompt(header, value);

  const activeFile = obsidianApp.workspace.getActiveFile();
  if (!activeFile) {
    notify(obsidianMod, "No hay ninguna nota activa para promover.");
    return;
  }

  const isEligible = SOURCE_PREFIXES.some((prefix) => activeFile.path.startsWith(prefix));
  if (!isEligible) {
    notify(
      obsidianMod,
      "Solo se pueden promover notas ubicadas en '00 Inbox/' o '90 Agent-Inbox/'."
    );
    return;
  }

  const destination = await suggester(
    ["30 Atlas (Concepto / Evergreen)", "10 Projects (Proyecto activo)"],
    ["atlas", "project"],
    "Destino de promocion"
  );
  if (!destination) {
    return;
  }

  const suggestedTitle = sanitizeFilename(activeFile.basename.replace(DATE_PREFIX_RE, ""));
  const rawTitle = await inputPrompt(
    "Titulo final de la nota (sin extension .md)",
    "Ej. Principios de Arquitectura",
    suggestedTitle
  );
  if (!rawTitle) {
    return;
  }

  const cleanTitle = sanitizeFilename(rawTitle);
  if (!cleanTitle) {
    notify(obsidianMod, "El titulo resultante no es valido para macOS/Windows.");
    return;
  }

  const targetFolder = destination === "atlas" ? "30 Atlas" : "10 Projects";
  const targetPath = `${targetFolder}/${cleanTitle}.md`;

  if (hasCaseInsensitiveCollision(obsidianApp, targetPath, activeFile.path)) {
    notify(obsidianMod, `Ya existe un archivo con nombre equivalente en '${targetPath}'.`);
    return;
  }

  let selectedMoc = DEFAULT_MOC;
  let selectedArea = "";
  let nextAction = "";

  if (destination === "atlas") {
    const mocs = listCandidateNotes(
      obsidianApp,
      "30 Atlas/",
      "moc",
      (file) => file.basename.startsWith("MOC - ")
    );
    const mocLabels = mocs.map((f) => f.basename);
    const mocValues = mocs.map((f) => `[[${f.basename}]]`);
    if (!mocValues.includes(DEFAULT_MOC)) {
      mocLabels.unshift("MOC - Indice General");
      mocValues.unshift(DEFAULT_MOC);
    }
    const picked = await suggester(mocLabels, mocValues, "Selecciona un MOC");
    if (!picked) {
      return;
    }
    selectedMoc = picked;
  } else {
    const areas = listCandidateNotes(obsidianApp, "20 Areas/", "area");
    if (areas.length > 0) {
      const areaLabels = ["(Sin Area)", ...areas.map((f) => f.basename)];
      const areaValues = ["", ...areas.map((f) => `[[${f.basename}]]`)];
      const picked = await suggester(areaLabels, areaValues, "Selecciona un Area");
      if (picked === null || picked === undefined) {
        return;
      }
      selectedArea = picked;
    }
    const promptedAction = await inputPrompt(
      "Próximo paso concreto (next_action, opcional)",
      "Ej. Definir alcance y primera tarea",
      ""
    );
    if (typeof promptedAction === "string") {
      nextAction = promptedAction.trim();
    }
  }

  const today = getTodayIso();

  await obsidianApp.fileManager.processFrontMatter(activeFile, (fm) => {
    fm.created = fm.created || today;
    fm.updated = today;
    if (!Array.isArray(fm.tags)) {
      fm.tags = [];
    }

    if (destination === "atlas") {
      fm.type = "concept";
      fm.status = "seed";
      fm.up = appendUniqueLink(fm.up, selectedMoc);
    } else {
      fm.type = "project";
      fm.status = "active";
      if (selectedArea) {
        fm.area = selectedArea;
        fm.up = appendUniqueLink(fm.up, selectedArea);
      } else {
        fm.up = appendUniqueLink(fm.up, DEFAULT_MOC);
      }
      if (nextAction) {
        fm.next_action = nextAction;
      } else if (typeof fm.next_action !== "string") {
        fm.next_action = "";
      }
    }
  });

  await obsidianApp.fileManager.renameFile(activeFile, targetPath);
  notify(obsidianMod, `Nota promovida a ${targetPath}`);
};
