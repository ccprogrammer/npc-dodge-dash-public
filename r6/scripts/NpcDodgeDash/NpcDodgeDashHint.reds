// NPC Dodge Dash - the HUD grenade slot's button hint. The input file binds the grenade action to both RB and B (the
// CET script lets the right one through), and the HUD shows its first key: RB. In the RB layout (grenade on B) the CET
// script sets the quest fact ndm_hint_b = 1, and the hint shows NpcGadgetHint instead (B / middle mouse only, an
// action nothing listens to). Applies when the HUD sets the hint up (loading a save).

@wrapMethod(GenericHotkeyController)
private final func InitializeButtonHint() -> Void {
  wrappedMethod();
  // the Kerenzikov icon (a copy of the cyberware slot): its own prompt, the mod's dodge key (NpcDodgeDashKzHud.reds)
  let kz: ref<ChargedHotkeyItemCyberwareController> = this as ChargedHotkeyItemCyberwareController;
  if IsDefined(kz) && kz.ndmKz {
    kz.NdmKzRefresh();
    return;
  }
  if Equals(this.m_hotkey, EHotkey.RB) && IsDefined(this.m_buttonHintController)
    && GameInstance.GetQuestsSystem(GetGameInstance()).GetFact(n"ndm_hint_b") > 0 {
    this.m_buttonHintController.SetInputAction(n"NpcGadgetHint");
  }
}
