---
description: >-
  Attach files such as readings, forms or rubrics to a Learning Object so that
  students in every activity using it can download them.
icon: paperclip
---

# Learning Object Resources

A Learning Object can carry a small set of **resource files**, such as readings, forms, reference sheets or rubrics. Every student in any class whose activity uses the Learning Object can download these files.

Resource files are separate from the EHR files on the [Managing EHR Files](../managing-ehr-files.md) page. They never appear on the Files page or in the EHR file picker. They belong to one Learning Object only.

***

## The Resources Tab

Open a Learning Object and select the **Resources** tab. It sits between **Student Instructions** and **Faculty Notes**.

![Resources tab in Course Designer mode, showing the allowed file types and size limits, two PDF resources with Edit, Move up, Move down and Delete buttons, a storage bar reading 664 KB of 10 MB used, and the Add a resource button](../../.gitbook/assets/lo-resources-tab-designer.png)

The tab begins with a note that only students enrolled in a course that uses this Learning Object can download the files.

Each resource in the list shows:

* its **title**, as a link with a download icon. Click the title to download the file.
* its **description**, if one was entered
* the original file name and size

When Course Designer mode is enabled, each row also has these buttons:

| Button                                  | What it does                                                                                                                                                              |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Edit** (pencil icon)                  | Change the title and description in place, then **Save** or **Cancel**. The file itself cannot be replaced; to change the file, delete the resource and upload a new one. |
| **Move up / Move down** (chevron icons) | Change the order of the list. Students see the resources in this order.                                                                                                   |
| **Delete** (trash icon)                 | Removes the resource after you confirm. Students can no longer download it. This cannot be undone.                                                                        |

If the Learning Object has no resources, the tab shows "No resources have been added to this Learning Object."

***

## Adding a Resource

In Course Designer mode, the tab shows the allowed file types and size limits above the list, and a storage bar below it, for example "664 KB of 10 MB used."

1. Click **Add a resource** and select a file from your computer.
2. Enter a **Title**. This is required, and it is the name students see.
3. Optionally enter a **Description**.
4. Click **Upload**, or **Cancel** to discard the file.

### Limits

This is a new feature, so its limits are deliberately tight:

| Limit                               | Value                                                         |
| ----------------------------------- | ------------------------------------------------------------- |
| Size of each file                   | 2 MB                                                          |
| Number of files per Learning Object | 5                                                             |
| Total size per Learning Object      | 10 MB                                                         |
| Allowed file types                  | PDF, images (JPEG, PNG, GIF, TIFF, BMP), text (TXT), and JSON |

When a Learning Object reaches the maximum number of files, the **Add a resource** button is replaced by a message until you delete a resource. A file that is too large, is the wrong type, or would exceed the total size is refused, and a message explains why.

{% hint style="info" %}
If you need more room for resource files, contact EdEHR.
{% endhint %}

***

## Where Students and Instructors See Resources

Resources appear only when the Learning Object has at least one. If there are none, these sections are hidden.

| Who             | Where                                                                                                                                                                                           |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Students**    | In the **Instructions** dialog inside the EHR, below the instructions. See [Finding Student Instructions](../../student-guides/navigating-the-edehr-interface/finding-student-instructions.md). |
| **Students**    | In the **Resources** row of their [Activity page](../../student-guides/navigating-the-student-workspace/lms-student-activity.md).                                                               |
| **Instructors** | On the **Resources** tab of the Learning Object page, without the editing buttons or the Add a resource section.                                                                                |
| **Instructors** | In the **Resources** card on the Content tab of the [Activity page](../../instructor-guides/instructor-dashboard/lms-instructor-activity.md).                                                   |

![Resources tab as an instructor sees it, showing the student access note and two PDF resources whose titles are download links, with no editing buttons](../../.gitbook/assets/lo-resources-tab-instructor.png)

Students and instructors can only download resources. They cannot add, edit, reorder or delete them.

Because a Learning Object can be shared by many activities, adding or removing a resource changes what students in all of those activities see.

***

## Duplicating, Exporting and Importing

Resource files travel with the Learning Object:

* **Duplicate** copies the resource files to the new Learning Object. The confirmation message says how many files will be copied.
* **Download** (export) includes the resource files inside the exported `.json` file.
* **Import** adds the resource files from that `.json` file to the new Learning Object. The import dialog lists the files it will add.

If a file cannot be copied, exported or imported, the Learning Object is still created or exported, and a message names the files that were left out. You can add those files again on the **Resources** tab.

Deleting a Learning Object also deletes its resource files.

***

## Related Topics

* [Learning Objects: Overview for Course Designers](learning-object-overview.md)
* [Learning Objects List](learning-objects-list.md)
* [Managing EHR Files](../managing-ehr-files.md)
