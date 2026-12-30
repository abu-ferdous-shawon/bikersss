frappe.provide("bikeparts");

bikeparts.shopCard = ({ label, icon, description, open }) => {
	const card = $("<button>", { type: "button", class: "shop-ui-card" }).on("click", open);
	$("<span>", { class: "shop-ui-icon", "aria-hidden": "true" })
		.html(frappe.utils.icon(icon, "lg")).appendTo(card);
	const copy = $("<span>", { class: "shop-ui-copy" }).appendTo(card);
	$("<strong>").text(label).appendTo(copy);
	$("<span>").text(description).appendTo(copy);
	return card;
};
