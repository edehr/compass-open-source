# Health Record Navigation Filtering

Real-world EHR systems put significant effort into deciding what appears in a clinician's navigation menu and what stays hidden. EdEHR offers a simplified version of that same idea: two independent controls, next to the search bar in the Health Record Navigation panel, let you control which pages show up in the menu.

Both controls are available to any user of the charting application — students and course designers see the same icons in the same place.

![Funnel and gear icons next to the search bar in the Health Record Navigation panel](../../.gitbook/assets/health-record-navigation-panel.png)

> These controls only appear on the EHR side of the navigation panel. The LIS side has a simpler, unfiltered list, so the search bar, funnel, and gear icons aren't shown there.

***

## Page filter (funnel icon)

The funnel icon toggles an automatic decluttering filter on or off.

| State        | Tooltip                                | Effect                                                                     |
| ------------ | -------------------------------------- | -------------------------------------------------------------------------- |
| On (default) | "Navigation menu is filtered"          | Hides individual pages that have no content, except as noted below.        |
| Off          | "Navigation menu is showing all pages" | Shows every page in every group, whether or not it has anything on it yet. |

When the filter is on, a page still appears in the menu if any of the following is true:

* It's one of a fixed set of pages EdEHR always shows (e.g., Demographics, Allergies, Vital Signs, MAR, Progress Notes, Lab Reports).
* It already has data on it, whether from the case study setup or something entered during the session.
* It has been opened at least once already in the current browser session.

Group headers (Patient Profile, Current Visit, Patient Chart, etc.) are always shown — the filter only hides or reveals individual pages inside a group.

This setting is saved in the browser's local storage on that device only. It is not tied to your account, so it does not follow you to a different computer or browser — there, the menu starts filtered again.

***

## EHR page filtering (gear icon)

The gear icon opens the **EHR page filtering** dialog, where you choose which pages appear in the navigation menu at all. Unlike the funnel's automatic hide/show behavior, this is a manual, per-page selection that you control directly.

![EHR page filtering dialog](../../.gitbook/assets/ehr-page-filtering.png)

* Every page and group in the health record has a checkbox. A checked page appears in the navigation menu; an unchecked page does not.
* A group checkbox reflects the state of its pages: checked when all pages in the group are selected, empty when none are, and a dash when only some are selected.
* A search field at the top of the dialog helps you find a specific page in a long list.
* Click **Apply** to save your selections and update the navigation menu.

This is a personal display setting — it changes what you see in the menu, not what data exists in the chart. A page you hide here still holds whatever data it has; hiding it only removes it from your navigation list.
