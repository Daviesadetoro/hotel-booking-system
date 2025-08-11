// Example: Alert if JS loads
console.log("JavaScript is active.");

// Example: Auto-dismiss alert after 4 seconds
setTimeout(() => {
    const alert = document.querySelector('.alert');
    if (alert) alert.classList.remove('show');
}, 4000);
