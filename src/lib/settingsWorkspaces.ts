/**
 * Pure view-state derivation for Settings > Workspaces (issue #20).
 * Extracted so empty / no-match / populated states are unit-testable
 * without rendering the 39 KB component; the component keeps its markup.
 */
export type WorkspacesViewState = "empty" | "no-match" | "populated";

export function workspacesViewState(
  totalWorkspaces: number,
  visibleWorkspaces: number,
): WorkspacesViewState {
  if (totalWorkspaces <= 0) return "empty";
  if (visibleWorkspaces <= 0) return "no-match";
  return "populated";
}

export function workspacesEmptyMessage(state: WorkspacesViewState): {
  title: string;
  hint: string;
} | null {
  switch (state) {
    case "empty":
      return {
        title: "No workspaces configured",
        hint: "Create a workspace above, then add services to it.",
      };
    case "no-match":
      return {
        title: "No workspaces match this search",
        hint: "Change the search to see more workspaces.",
      };
    default:
      return null;
  }
}

/** Minimum window from tauri.conf.json; settings must stay usable there. */
export const SETTINGS_MIN_WINDOW = { width: 760, height: 520 } as const;

export function settingsFitsWindow(width: number, height: number): boolean {
  return width >= SETTINGS_MIN_WINDOW.width && height >= SETTINGS_MIN_WINDOW.height;
}
