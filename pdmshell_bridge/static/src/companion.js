/** @odoo-module **/
import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class PDMShellCompanion extends Component {
    static template = "pdmshell_bridge.Companion";
    static props = ["*"];
    setup() { this.action = useService("action"); }
    openProducts() { return this.action.doAction("pdmshell_bridge.action_products"); }
    openBoms() { return this.action.doAction("pdmshell_bridge.action_boms"); }
}
registry.category("actions").add("pdmshell_bridge.companion", PDMShellCompanion);
