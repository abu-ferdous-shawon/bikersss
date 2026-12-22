window.addEventListener(
	"keydown",
	(event) => {
		if (!frappe.boot?.bikeparts_hide_search) return;
		if ((event.ctrlKey || event.metaKey) && ["k", "g"].includes(event.key.toLowerCase())) {
			event.preventDefault();
			event.stopImmediatePropagation();
		}
	},
	true
);