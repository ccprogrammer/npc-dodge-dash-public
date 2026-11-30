// NPC Dodge Dash - a line on the Kerenzikov's and the Sandevistan's tooltips about what each one unlocks in the mod
// (Kerenzikov = the hold dodge, Sandevistan = the tap dash; same approach as Sandevistan Dodge's tooltip).

@wrapMethod(UIInventoryItemModsManager)
private final func FetchModsDataPackages(inventoryItem: wref<UIInventoryItem>) -> Void {
  wrappedMethod(inventoryItem);
  if !IsDefined(inventoryItem) {
    return;
  }
  let text: String = "";
  if NpcDodgeDashIs(inventoryItem, n"Kerenzikov", "Kerenzikov") {
    text = NpcDodgeDashHighlight("Hold") + " the dash button to " + NpcDodgeDashHighlight("dodge bullets") + ".\n"
      + "Charges: " + NpcDodgeDashHighlight("Technical Ability") + ". Each dodge uses 1, refilling "
      + NpcDodgeDashHighlight("1 per second") + " (1 s after the last dodge).\n"
      + "Empty: dodging is locked until full, refilling " + NpcDodgeDashHighlight("2 per second") + ".";
  } else {
    if NpcDodgeDashIs(inventoryItem, n"Sandevistan", "Sandevistan") {
      text = NpcDodgeDashHighlight("Tap") + " the dash button to " + NpcDodgeDashHighlight("dash continuously") + ".\n"
        + "Each dash uses " + NpcDodgeDashHighlight("stamina") + ".";
    }
  }
  if StrLen(text) > 0 {
    let entry: ref<UIInventoryItemModDataPackage> = new UIInventoryItemModDataPackage();
    entry.Description = text;
    ArrayPush(this.m_mods, entry);
  }
}

public func NpcDodgeDashIs(inventoryItem: wref<UIInventoryItem>, tag: CName, name: String) -> Bool {
  let record: wref<Item_Record> = inventoryItem.GetItemRecord();
  if IsDefined(record) && record.TagsContains(tag) {
    return true;
  }
  return StrContains(inventoryItem.GetName(), name);
}

public func NpcDodgeDashHighlight(text: String) -> String {
  return "<Rich color=\"TooltipText.cyberwareDescriptionHighlightColor\" style=\"Semi-Bold\">" + text + "</>";
}
