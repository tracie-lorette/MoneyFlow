document.addEventListener("DOMContentLoaded", function() {
    const selDate = document.getElementById("filter-date");
    const selStatus = document.getElementById("sel-status");
    const selType = document.getElementById("sel-type");
    const selCategory = document.getElementById("sel-category");
    const selSub = document.getElementById("sel-subcategory");
    const tableBody = document.querySelector(".records-table tbody");

    function filterTable() {
        const date = selDate ? selDate.value : "";
        const statusId = selStatus ? selStatus.value : "";
        const typeId = selType ? selType.value : "";
        const catId = selCategory ? selCategory.value : "";
        const subId = selSub ? selSub.value : "";

        Array.from(tableBody.rows).forEach(row => {
            if (row.cells.length < 7) return;

            const rowDate = row.cells[0].dataset.date;
            const rowStatus = row.cells[1].dataset.id;
            const rowType = row.cells[2].dataset.id;
            const rowCat = row.cells[3].dataset.id;
            const rowSub = row.cells[4].dataset.id;

            let show = true;
            if (date && rowDate !== date) show = false;
            if (statusId && rowStatus !== statusId) show = false;
            if (typeId && rowType !== typeId) show = false;
            if (catId && rowCat !== catId) show = false;
            if (subId && rowSub !== subId) show = false;

            row.style.display = show ? "" : "none";
        });
    }

    [selDate, selStatus, selType, selCategory, selSub].forEach(el => {
        if (el) el.addEventListener("change", filterTable);
    });

    filterTable();
});
