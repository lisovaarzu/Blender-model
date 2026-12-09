using System;
using System.Globalization;
using TMPro;
using UnityEngine;

namespace OperationBlooming.MonitorUI
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(TextMeshProUGUI))]
    public sealed class MonitorCountdownDisplay : MonoBehaviour
    {
        private TextMeshProUGUI label;
        private int displayedSeconds = -1;

        // Call on binding and whenever the existing game timer reports a new value.
        public void SetRemainingSeconds(float remainingSeconds)
        {
            if (label == null)
                label = GetComponent<TextMeshProUGUI>();

            if (float.IsNaN(remainingSeconds) || float.IsInfinity(remainingSeconds))
            {
                label.text = "--:--";
                displayedSeconds = -1;
                return;
            }

            int wholeSeconds = (int)Math.Min(int.MaxValue,
                Math.Ceiling(Math.Max(0d, remainingSeconds)));
            if (wholeSeconds == displayedSeconds)
                return;

            displayedSeconds = wholeSeconds;
            label.text = string.Format(CultureInfo.InvariantCulture, "{0:00}:{1:00}",
                wholeSeconds / 60, wholeSeconds % 60);
        }
    }
}
