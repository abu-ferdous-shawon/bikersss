frappe.provide("bikeparts");

bikeparts.shopMetric = (label, value) => {
	const card = $("<button>", { type: "button", class: "shop-ui-card shop-ui-metric" });
	$("<span>").text(label).appendTo(card);
	$("<strong>").text(value).appendTo(card);
	return card;
};

bikeparts.shopState = (parent, message, retry) => {
	const state = $("<div>", { class: "shop-ui-state", role: "status" }).appendTo(parent);
	$("<span>").text(message).appendTo(state);
	if (retry) $("<button>", { class: "shop-ui-control", type: "button" })
		.text(__("Try again")).on("click", retry).appendTo(state);
};

bikeparts.shopCard = ({ label, icon, description, open }) => {
	const card = $("<button>", { type: "button", class: "shop-ui-card" }).on("click", open);
	$("<span>", { class: "shop-ui-icon", "aria-hidden": "true" })
		.html(frappe.utils.icon(icon, "lg")).appendTo(card);
	const copy = $("<span>", { class: "shop-ui-copy" }).appendTo(card);
	$("<strong>").text(label).appendTo(copy);
	$("<span>").text(description).appendTo(copy);
	return card;
};
