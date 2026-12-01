export const THEMES = Object.freeze([
  Object.freeze({id:"diamond-horizon",name:"Diamond Horizon",canvas:"#11152D",surface:"#11152D",accent:"#E98BAF",secondary:"#B77991",action:"#D6A542",technical:"#67E8F9",text:"#FFFFFF"}),
  Object.freeze({id:"royal-rose",name:"Royal Rose",canvas:"#11152D",surface:"#11152D",accent:"#B77991",secondary:"#E98BAF",action:"#FFD700",technical:"#67E8F9",text:"#FFFFFF"}),
  Object.freeze({id:"golden-voyage",name:"Golden Voyage",canvas:"#11152D",surface:"#11152D",accent:"#D6A542",secondary:"#B77991",action:"#E98BAF",technical:"#67E8F9",text:"#FFFFFF"})
]);

export function getThemeForPromptCount(promptCount) {
  const count = Number.isSafeInteger(promptCount) && promptCount > 0 ? promptCount : 0;
  const themeIndex = Math.floor(count / 10) % THEMES.length;
  return THEMES[themeIndex];
}

export function shouldRotateTheme(promptCount) {
  return Number.isSafeInteger(promptCount) && promptCount > 0 && promptCount % 10 === 0;
}

export function applyTheme(root, theme) {
  if (!root || !theme) return;
  const tokens = {
    "--canvas": theme.canvas,
    "--surface": theme.surface,
    "--accent": theme.accent,
    "--secondary": theme.secondary,
    "--action": theme.action,
    "--technical": theme.technical,
    "--text": theme.text
  };
  for (const [name, value] of Object.entries(tokens)) root.style.setProperty(name, value);
}
