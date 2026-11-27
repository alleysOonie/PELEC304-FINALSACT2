document.addEventListener("DOMContentLoaded", function () {
    document.addEventListener("keydown", function (event) {
        if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
            const search = document.querySelector(".search-box input");
            if (search) {
                event.preventDefault();
                search.focus();
            }
        }
    });
});
