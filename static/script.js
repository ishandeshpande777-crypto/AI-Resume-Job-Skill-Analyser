
// ======================================
// EXISTING RESUME FORM VALIDATION
// ======================================

const form = document.getElementById("resumeForm");

if (form) {

    form.addEventListener("submit", function(event) {

        const resume = document.getElementById("resume");

        const jobDescription =
            document.getElementById("job_description");

        if (!resume.files.length) {
            alert("Please upload your resume.");
            event.preventDefault();
            return;
        }

        if (!resume.files[0].name.toLowerCase().endsWith(".pdf")) {
            alert("Please select a PDF file.");
            event.preventDefault();
            return;
        }

        if (!jobDescription.value.trim()) {
            alert("Please enter a job description.");
            event.preventDefault();
            return;
        }

        const button = document.getElementById("analyzeBtn");

        button.innerText = "Analysing Resume...";
        button.disabled = true;

    });

}


// ======================================
// COPY RESULT SUMMARY
// ======================================

const copyBtn = document.getElementById("copyBtn");

if (copyBtn) {

    copyBtn.addEventListener("click", async function() {

        const summary =
            document.getElementById("shareSummary").innerText.trim();

        try {

            await navigator.clipboard.writeText(summary);

            alert("Analysis summary copied successfully!");

        } catch (error) {

            // Fallback for browsers where clipboard API is unavailable

            const textarea = document.createElement("textarea");

            textarea.value = summary;

            document.body.appendChild(textarea);

            textarea.select();

            const copied = document.execCommand("copy");

            textarea.remove();

            if (copied) {
                alert("Analysis summary copied successfully!");
            } else {
                alert("Unable to copy summary. Please try again.");
            }

        }

    });

}


// ======================================
// SHARE ANALYSIS
// ======================================

const shareBtn = document.getElementById("shareBtn");

if (shareBtn) {

    shareBtn.addEventListener("click", async function() {

        const summary =
            document.getElementById("shareSummary").innerText.trim();

        const shareData = {

            title: "AI Resume Analysis Report",

            text: summary

        };

        try {

            if (navigator.share) {

                await navigator.share(shareData);

            } else {

                // Fallback for unsupported browsers

                await navigator.clipboard.writeText(summary);

                alert(
                    "Sharing is not supported in this browser. " +
                    "Your analysis summary has been copied instead."
                );

            }

        } catch (error) {

            if (error.name !== "AbortError") {

                alert("Unable to share the analysis. Please try copying it.");

            }

        }

    });

}

