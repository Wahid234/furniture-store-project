
function getCSRFToken() {
    let cookieValue = null;
    const name = 'csrftoken';
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

document.querySelectorAll('.icon-cross').forEach(btn => {
    btn.addEventListener('click', function () {
        const productId = this.dataset.productId;
        const icon = this.querySelector('.cart-icon');
		if (!icon) {
            console.error("❌ لم يتم العثور على أيقونة المنتج داخل الزر");
            return;
        }

        fetch(`/cart/toggle/${productId}/`, {
            method: "POST",
            headers: {
                "X-CSRFToken": getCSRFToken(),
                "X-Requested-With": "XMLHttpRequest"
            }
        })
        .then(res => res.json())
        .then(data => {
			console.log("🔍 استجابة السيرفر:", data);
           if (data.status === "added") {
                icon.src = "/static/images/delete-cart-item-icon.svg";
                icon.title = "حذف من السلة";
            } else if (data.status === "removed") {
                icon.src = "/static/images/add-to-cart-icon.svg";
                icon.title = "أضف إلى السلة";
            } else {
                console.warn("⚠️ استجابة غير متوقعة:", data);
            }
        })
        .catch(err => console.error("⚠️ خطأ أثناء الاتصال:", err));
    });
});

document.querySelectorAll(".wishlist-btn").forEach(button => {
    button.addEventListener("click", function() {
        const productId = this.dataset.productId;
        const icon = this.querySelector("i");

        fetch(`/wishlist/toggle/${productId}/`, {
            method: "POST",
            headers: {
                "X-CSRFToken": getCSRFToken(),
                "X-Requested-With": "XMLHttpRequest"
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.status === "added") {
                icon.classList.remove("far", "text-dark");
                icon.classList.add("fas", "text-danger");
            } else {
                icon.classList.remove("fas", "text-danger");
                icon.classList.add("far", "text-dark");
            }
        })
        .catch(error => console.error("Error:", error));
    });
});
