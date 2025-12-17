const addBtn = document.getElementById('addProductBtn');
const saveBtn = document.getElementById('saveBtn');
const cancelBtn = document.getElementById('cancelBtn');
const productList = document.getElementById('productList');
const searchInput = document.getElementById('search');

const editorTitle = document.getElementById('editorTitle');
const editorForm = document.getElementById('editorForm');
const editorHint = document.getElementById('editorHint');
const productNameInput = document.getElementById('productName');
const productPriceInput = document.getElementById('productPrice');
const productDescriptionInput = document.getElementById('productDescription');
const productCountSpan = document.getElementById('count');

let editingProductId = null;
let selectedProductItem = null; // Track selected product DOM element
const API_BASE = "http://127.0.0.1:8000"; // Adjust if needed

// Fetch and render products
async function loadProducts() {
    productList.innerHTML = '';
    try {
        const res = await fetch(`${API_BASE}/products/`);
        const products = await res.json();
        productCountSpan.innerText = `Total Products: ${products.length}`;
        products.forEach(addProductToDOM);
    } catch (err) {
        console.error("Error fetching products:", err);
    }
}

// Add or update a single product in the DOM
function updateProductInDOM(product) {
    let existingItem = Array.from(productList.getElementsByClassName('product-item'))
        .find(item => parseInt(item.dataset.id) === product.id);

    if (existingItem) {
        existingItem.querySelector('span').innerText = `${product.name} - $${product.cost_price}`;
    } else {
        addProductToDOM(product);
    }
}

// Add product item to DOM (with Edit and Delete buttons)
function addProductToDOM(product) {
    const div = document.createElement('div');
    div.className = 'product-item';
    div.dataset.id = product.id;

    div.innerHTML = `
        <span>${product.name} - $${product.cost_price}</span>
        <div>
            <button class="edit-btn" aria-label="add button">🖊️</button>
            <button class="delete-btn" aria-label="delete button">&minus;</button>
        </div>
    `;

    // Edit button
    div.querySelector('.edit-btn').onclick = (e) => {
        e.stopPropagation();
        openEditor(product, div);
    };

    // Delete button
    div.querySelector('.delete-btn').onclick = async (e) => {
        e.stopPropagation();
        if (!confirm(`Are you sure you want to delete "${product.name}"?`)) return;

        try {
            await fetch(`${API_BASE}/products/${product.id}`, { method: 'DELETE' });

            // Remove from DOM
            if (selectedProductItem === div) selectedProductItem = null;
            div.remove();
        } catch (err) {
            console.error("Error deleting product:", err);
        }
    };

    // Click on div selects product
    div.onclick = () => {
        openEditor(product, div);
    };

    productList.appendChild(div);
}

// Open editor for editing product
function openEditor(product, divElement) {
    editingProductId = product.id;
    editorTitle.innerText = 'Edit Product';
    editorForm.style.display = 'flex';
    editorHint.style.display = 'none';
    productNameInput.value = product.name;
    productPriceInput.value = product.cost_price;
    productDescriptionInput.value = product.description || '';

    // Highlight selected product
    if (selectedProductItem) selectedProductItem.classList.remove('selected');
    selectedProductItem = divElement;
    selectedProductItem.classList.add('selected');
}

// Open editor for adding new product
addBtn.onclick = () => {
    editingProductId = null;
    editorTitle.innerText = 'Add Product';
    editorForm.style.display = 'flex';
    editorHint.style.display = 'none';
    productNameInput.value = '';
    productPriceInput.value = '';
    productDescriptionInput.value = '';

    // Clear highlight
    if (selectedProductItem) {
        selectedProductItem.classList.remove('selected');
        selectedProductItem = null;
    }
};

// Cancel editing
cancelBtn.onclick = () => {
    editorForm.style.display = 'none';
    editorHint.style.display = 'block';
    editingProductId = null;

    // Clear highlight
    if (selectedProductItem) {
        selectedProductItem.classList.remove('selected');
        selectedProductItem = null;
    }
};

// Save product (add or update)
editorForm.onsubmit = async (e) => {
    e.preventDefault(); // stop default page reload
    
    const name = productNameInput.value.trim();
    const cost_price = parseFloat(productPriceInput.value);
    const description = productDescriptionInput.value.trim();

    if (!name || !cost_price) {
        alert("Name and price are required.");
        return;
    }

    const payload = { name, cost_price, description };

    try {
        let res, product;

        if (editingProductId) {
            res = await fetch(`${API_BASE}/products/${editingProductId}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
        } else {
            res = await fetch(`${API_BASE}/products/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
        }

        product = await res.json();
        updateProductInDOM(product);

        editorForm.style.display = 'none';
        editorHint.style.display = 'block';
        editingProductId = null;

        if (selectedProductItem) {
            selectedProductItem.classList.remove('selected');
            selectedProductItem = null;
        }

    } catch (err) {
        console.error("Error saving product:", err);
    }
};


// Filter products
searchInput.addEventListener('input', () => {
    const query = searchInput.value.toLowerCase();
    Array.from(productList.getElementsByClassName('product-item')).forEach(item => {
        item.style.display = item.innerText.toLowerCase().includes(query) ? '' : 'none';
    });
});

// Initial load
loadProducts();
