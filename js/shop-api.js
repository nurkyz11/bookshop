const productList=document.querySelector("#product-list");
const catalogStatus=document.querySelector("#catalog-status");
const cartItems=document.querySelector("#cart-items");
const cartTotal=document.querySelector("#cart-total");
const checkoutButton=document.querySelector("#checkout-button");
const checkoutStatus=document.querySelector("#checkout-status");
let products=[];let cart=[];

async function loadProducts(){
 if(!productList)return;
 try{const response=await fetch("/api/products");if(!response.ok)throw new Error("Could not load products.");
 products=await response.json();renderProducts();catalogStatus.textContent=products.length+" books in the collection";}
 catch(error){catalogStatus.textContent="The shop server is not running. Start server.py and refresh.";}
}
function escapeHtml(value){return String(value).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[c]));}
function renderProducts(){productList.innerHTML=products.map((book,index)=>`
<article class="product-card"><div class="book-cover cover-${(index%6)+1}">${escapeHtml(book.name)}</div>
<h3>${escapeHtml(book.name)}</h3><p class="product-author">by ${escapeHtml(book.author)} · ${escapeHtml(book.genre)}</p>
<div class="product-bottom"><span class="price">$ ${Number(book.price).toFixed(2)}</span><button class="add-button" type="button" data-add="${book.id}">Add to basket</button></div></article>`).join("");}
function addToCart(productId){const book=products.find(item=>item.id===Number(productId));if(!book)return;const existing=cart.find(item=>item.id===book.id);if(existing)existing.quantity+=1;else cart.push({...book,quantity:1});renderCart();}
function renderCart(){if(!cartItems||!cartTotal)return;if(cart.length===0)cartItems.innerHTML='<li class="muted">Your basket is empty.</li>';else cartItems.innerHTML=cart.map(item=>`<li>${escapeHtml(item.name)} × ${item.quantity} — $${(item.price*item.quantity).toFixed(2)}</li>`).join("");const total=cart.reduce((sum,item)=>sum+item.price*item.quantity,0);cartTotal.textContent="$"+total.toFixed(2);}
async function placeOrder(){const userId=Number(localStorage.getItem("bookshopUserId"));if(!userId){checkoutStatus.textContent="Please create an account first.";return;}if(cart.length===0){checkoutStatus.textContent="Add a book before placing an order.";return;}
 try{const response=await fetch("/api/orders",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({user_id:userId,items:cart.map(item=>({product_id:item.id,quantity:item.quantity}))})});const result=await response.json();if(!response.ok)throw new Error(result.error||"Order could not be placed.");cart=[];renderCart();checkoutStatus.textContent="Order #"+result.order_ids.join(", ")+" placed successfully!";}
 catch(error){checkoutStatus.textContent=error.message;}}
if(productList){productList.addEventListener("click",event=>{const button=event.target.closest("[data-add]");if(button)addToCart(button.dataset.add);});loadProducts();}
if(checkoutButton)checkoutButton.addEventListener("click",placeOrder);
const registerForm=document.querySelector("#register-form");
if(registerForm){registerForm.addEventListener("submit",async event=>{event.preventDefault();const message=document.querySelector("#register-message");const account=Object.fromEntries(new FormData(registerForm).entries());
 try{const response=await fetch("/api/register",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(account)});const result=await response.json();if(!response.ok)throw new Error(result.error||"Registration failed.");localStorage.setItem("bookshopUserId",result.user_id);message.textContent="Account created! You can now place an order.";registerForm.reset();}
 catch(error){message.textContent=error.message;}});}