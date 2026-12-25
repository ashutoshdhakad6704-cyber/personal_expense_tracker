const API_URL = "/expenses";

const form = document.getElementById("expense-form");
const submitButton = document.getElementById("submit-button");
const cancelButton = document.getElementById("cancel-button");

const nameInput = document.getElementById("name");
const amountInput = document.getElementById("amount");
const categoryInput = document.getElementById("category");
const dateInput = document.getElementById("date");

const expenseList = document.getElementById("expense-list");
const totalAmount = document.getElementById("total-amount");
const totalCount = document.getElementById("total-count");
const message = document.getElementById("message");

let editingId = null;

let allExpenses = [];

const searchInput = document.getElementById("search-input");

const categoryFilter = document.getElementById("category-filter");

const monthFilter = document.getElementById("month-filter");

const clearFilters = document.getElementById("clear-filters");

const categoryChart = document.getElementById("category-chart");

const filterCount = document.getElementById("filter-count");


// Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: "INR"
    }).format(amount);
}


// Display success or error message
function showMessage(text, isError = false) {
    message.textContent = text;
    message.style.color = isError ? "red" : "green";
}


// Send HTTP request
async function apiRequest(url, options = {}) {

    const response = await fetch(url, options);

    const data = await response.json().catch(() => null);

    if (!response.ok) {
        const error = data?.detail;

        if (Array.isArray(error)) {
            throw new Error(error.map(item => item.msg).join(", "));
        }

        throw new Error(
            typeof error === "string"
                ? error
                : "Request failed: " + response.status
        );
    }

    return data;
}


// Fetch all expenses
async function loadExpenses() {

    allExpenses = await apiRequest(API_URL);

    populateCategories();

    applyFilters();
}

function populateCategories() {

    const selectedCategory = categoryFilter.value;

    const categories = [
        ...new Set(allExpenses.map(expense => expense.category))
    ];

    categoryFilter.replaceChildren(
        new Option("All Categories", "")
    );

    categories.sort().forEach(category => {

        categoryFilter.add(
            new Option(category, category)
        );

    });

    if (categories.includes(selectedCategory)) {
        categoryFilter.value = selectedCategory;
    }
}

function applyFilters() {

    const search = searchInput.value.trim().toLowerCase();

    const category = categoryFilter.value;

    const month = monthFilter.value;

    const filteredExpenses = allExpenses.filter(expense => {

        const matchesSearch = expense.name
            .toLowerCase()
            .includes(search);

        const matchesCategory =
            category === "" || expense.category === category;

        const matchesMonth =
            month === "" || expense.date.startsWith(month);

        return matchesSearch
            && matchesCategory
            && matchesMonth;
    });

    displayExpenses(filteredExpenses);

    updateSummary(filteredExpenses);

    displayCategoryChart(filteredExpenses);

    filterCount.textContent =
        `Showing ${filteredExpenses.length} of ${allExpenses.length} expenses`;
}

function updateSummary(expenses) {

    const total = expenses.reduce(
        (sum, expense) => sum + expense.amount,
        0
    );

    totalAmount.textContent = formatCurrency(total);

    totalCount.textContent = expenses.length;
}

function displayCategoryChart(expenses) {

    categoryChart.replaceChildren();

    if (expenses.length === 0) {

        const message = document.createElement("p");

        message.className = "empty-chart";

        message.textContent = "No spending data available.";

        categoryChart.appendChild(message);

        return;
    }

    const categoryTotals = new Map();

    let total = 0;

    expenses.forEach(expense => {

        const previousAmount =
            categoryTotals.get(expense.category) || 0;

        categoryTotals.set(
            expense.category,
            previousAmount + expense.amount
        );

        total += expense.amount;
    });

    const sortedCategories = [...categoryTotals.entries()]
        .sort((a, b) => b[1] - a[1]);

    sortedCategories.forEach(([category, amount]) => {

        const percentage = total > 0
            ? (amount / total) * 100
            : 0;

        const item = document.createElement("div");
        item.className = "chart-item";

        const label = document.createElement("div");
        label.className = "chart-label";

        const categoryName = document.createElement("span");
        categoryName.textContent = category;

        const categoryAmount = document.createElement("span");
        categoryAmount.textContent =
            `${formatCurrency(amount)} (${percentage.toFixed(1)}%)`;

        label.append(categoryName, categoryAmount);

        const track = document.createElement("div");
        track.className = "chart-track";

        const bar = document.createElement("div");
        bar.className = "chart-bar";
        bar.style.width = percentage + "%";

        track.appendChild(bar);

        item.append(label, track);

        categoryChart.appendChild(item);
    });
}

// Display expenses in the HTML table
function displayExpenses(expenses) {

    expenseList.replaceChildren();

    if (expenses.length === 0) {

        const row = expenseList.insertRow();
        const cell = row.insertCell();

        cell.colSpan = 6;
        cell.textContent = "No expenses found";

        return;
    }

    expenses.forEach(expense => {

        const row = expenseList.insertRow();

        const values = [
            expense.id,
            expense.name,
            formatCurrency(expense.amount),
            expense.category,
            expense.date
        ];

        values.forEach(value => {
            const cell = row.insertCell();
            cell.textContent = value;
        });

        const actions = row.insertCell();

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";

        editButton.addEventListener("click", () => {
            editExpense(expense);
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";

        deleteButton.addEventListener("click", () => {
            deleteExpense(expense.id);
        });

        actions.append(editButton, deleteButton);

    });
}


// Add or update expense
form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const expense = {
        name: nameInput.value.trim(),
        amount: Number(amountInput.value),
        category: categoryInput.value,
        date: dateInput.value
    };

    submitButton.disabled = true;

    try {

        if (editingId === null) {

            await apiRequest(API_URL, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(expense)
            });

            showMessage("Expense added successfully!");

        } else {

            await apiRequest(API_URL + "/" + editingId, {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(expense)
            });

            showMessage("Expense updated successfully!");
        }

        resetForm();

        await loadExpenses();

    } catch (error) {

        showMessage(error.message, true);

    } finally {

        submitButton.disabled = false;
    }
});


// Populate the form for editing
function editExpense(expense) {

    editingId = expense.id;

    nameInput.value = expense.name;
    amountInput.value = expense.amount;

    const categoryExists = Array.from(categoryInput.options)
        .some(option => option.value === expense.category);

    if (!categoryExists) {
        categoryInput.add(new Option(
            expense.category,
            expense.category
        ));
    }

    categoryInput.value = expense.category;
    dateInput.value = expense.date;

    submitButton.textContent = "Update Expense";
    cancelButton.hidden = false;

    showMessage("Editing expense ID: " + expense.id);

    form.scrollIntoView({ behavior: "smooth" });
}


// Delete an expense
async function deleteExpense(id) {

    const confirmed = confirm(
        "Are you sure you want to delete this expense?"
    );

    if (!confirmed) {
        return;
    }

    try {

        await apiRequest(API_URL + "/" + id, {
            method: "DELETE"
        });

        if (editingId === id) {
            resetForm();
        }

        showMessage("Expense deleted successfully!");

        await loadExpenses();

    } catch (error) {

        showMessage(error.message, true);
    }
}


// Reset the form
function resetForm() {

    form.reset();

    editingId = null;

    submitButton.textContent = "Add Expense";

    cancelButton.hidden = true;
}


// Cancel editing
cancelButton.addEventListener("click", () => {

    resetForm();

    showMessage("Editing cancelled.");

});

searchInput.addEventListener("input", applyFilters);

categoryFilter.addEventListener("change", applyFilters);

monthFilter.addEventListener("change", applyFilters);

clearFilters.addEventListener("click", () => {

    searchInput.value = "";

    categoryFilter.value = "";

    monthFilter.value = "";

    applyFilters();
});


// Load expenses when the page opens
loadExpenses().catch(error => {
    showMessage("Could not load expenses: " + error.message, true);
});