import { describe, expect, it } from "vitest";
import {
  SETTINGS_MIN_WINDOW,
  settingsFitsWindow,
  workspacesEmptyMessage,
  workspacesViewState,
} from "./settingsWorkspaces";

describe("Settings > Workspaces view state", () => {
  it("distinguishes empty, no-match, and populated", () => {
    expect(workspacesViewState(0, 0)).toBe("empty");
    expect(workspacesViewState(3, 0)).toBe("no-match");
    expect(workspacesViewState(3, 2)).toBe("populated");
  });

  it("gives the right empty-state copy and none when populated", () => {
    expect(workspacesEmptyMessage("empty")?.title).toBe("No workspaces configured");
    expect(workspacesEmptyMessage("no-match")?.title).toBe(
      "No workspaces match this search",
    );
    expect(workspacesEmptyMessage("populated")).toBeNull();
  });

  it("pins the minimum settings window at 760x520", () => {
    expect(SETTINGS_MIN_WINDOW).toEqual({ width: 760, height: 520 });
    expect(settingsFitsWindow(760, 520)).toBe(true);
    expect(settingsFitsWindow(759, 520)).toBe(false);
  });
});
