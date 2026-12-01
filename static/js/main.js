
document.addEventListener("DOMContentLoaded", function () {

    const growButton = document.getElementById("growButton");

    const gardenScene = document.getElementById("gardenScene");

    const growMessage = document.getElementById("growMessage");


    if (growButton && gardenScene) {

        growButton.addEventListener("click", function () {

            gardenScene.classList.remove("grown");

            // Restart animation
            void gardenScene.offsetWidth;

            gardenScene.classList.add("grown");

            growMessage.textContent =
                "Look! A beautiful little garden, blooming just for you. 🌸";

            growButton.textContent = "Bloom Again 🌹";

        });

    }

});
