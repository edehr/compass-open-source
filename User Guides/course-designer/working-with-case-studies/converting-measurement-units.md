# Converting Measurement Units

The **Convert Measurement Units** button appears on the Case Study page and is visible only when Course Designer Mode is enabled. It lets you bulk-convert numeric measurement values stored in the case study's patient chart between metric and imperial units.

![](<../../.gitbook/assets/CaseStudyConvertUnitsButton.png>)

***

## Why this matters

EdEHR displays unit labels (cm, kg, °C or in, lb, °F) based on a single institution-wide setting: **Measurement System** in Account Constants. The EHR applies this label automatically — the case study stores only numbers, not unit labels.

This means the numbers stored in your case study must match the measurement system your institution uses. If your institution is set to imperial, height should be stored in inches, weight in pounds, and temperature in Fahrenheit. Use Convert Measurement Units to transform a metric case study into imperial (or vice versa) before sharing it with students.

{% hint style="warning" %}
**Align your case study with your institution's measurement system.** If the stored values and the Account Constants setting are mismatched, the EHR will display the wrong label next to each number — for example, showing a weight of 154 with a "kg" label when the value is actually in pounds.
{% endhint %}

***

## Using the dialog

Click **Convert Measurement Units** on the Case Study page to open the dialog.

![](<../../.gitbook/assets/CaseStudyConvertUnitsDialog.png>)

The dialog shows:

* **Current measurement system** — the Account Constants setting for your institution, displayed at the top as a reminder of the target you are aligning to.
* **Measurement fields with values** — all fields in the case study that have stored values, grouped by EHR page.

To convert values:

1. Select the individual fields you want to convert, or use **Select all**.
2. Click **Convert selected to metric** or **Convert selected to imperial**.
3. The numeric values are recalculated using standard conversion factors.
4. Click **Save** to write the converted numbers back into the case study.

***

## Supported conversions

| Type | Metric | Imperial |
|------|--------|----------|
| Temperature | °C | °F |
| Weight | kg | lb |
| Length / Height | cm | in |

Fields covered include vitals (temperature), demographics (height, weight), pediatric and newborn measures, respiratory data, transfusion temperatures, lines and devices lengths, and others.

***

## What this does not do

* Does not affect live student activity data — only the case study.
* Does not change the Account Constants measurement system setting.
* Does not affect EHR page definitions or field labels.
* Does not automatically detect or correct a partially-converted case study — you select which fields to convert.
