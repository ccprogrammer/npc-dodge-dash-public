// NPC Dodge Dash - the Kerenzikov charge on the HUD, next to the Sandevistan in the bottom-left row.
// The row spawns one more copy of the game's cyberware hotkey widget (named ndm_kerenzikov); that copy shows the
// equipped Kerenzikov and the mod's Kerenzikov charge (kept by the CET script, which calls NpcDodgeDashKzHud.Set when
// it changes) instead of the Sandevistan: the bar fills as it recharges, and it's red while it's locked (emptied, until
// full again).

public class NpcDodgeDashKzHud extends ScriptableSystem {
  public let charge: Float;      // 0..1
  public let locked: Bool;       // emptied: red until full
  public let show: Bool;         // mod on and a Kerenzikov equipped
  public let spawning: Bool;     // true while the row spawns our copy (a controller starting then is ours)
  public let padKey: CName;      // the dodge keys (EInputKey names, e.g. IK_Pad_RightShoulder / IK_Mouse5), for the prompt
  public let kbKey: CName;
  public let ctrl: wref<ChargedHotkeyItemCyberwareController>;

  public static func Get() -> ref<NpcDodgeDashKzHud> {
    return GameInstance.GetScriptableSystemsContainer(GetGameInstance()).Get(n"NpcDodgeDashKzHud") as NpcDodgeDashKzHud;
  }

  // from the CET script
  public static func Set(charge: Float, locked: Bool, show: Bool) -> Bool {
    let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
    if !IsDefined(s) {
      return false;   // no game yet: the script sends it again
    }
    let full: Bool = NotEquals(show, s.show);   // shown / hidden: the full refresh; else only the bar and state
    s.charge = charge;
    s.locked = locked;
    s.show = show;
    if IsDefined(s.ctrl) {
      if full {
        s.ctrl.NdmKzRefresh();
      } else {
        s.ctrl.NdmKzCharge(s);
      }
    }
    return true;
  }

  // from the CET script every few seconds: the full refresh (a different Kerenzikov equipped)
  public static func Refresh() -> Void {
    let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
    if IsDefined(s) && IsDefined(s.ctrl) {
      s.ctrl.NdmKzRefresh();
    }
  }

  // from the CET script: the picked dodge keys as EInputKey names ("" = none), for the prompt under the icon
  public static func SetKeys(pad: String, kb: String) -> Bool {
    let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
    if !IsDefined(s) || !IsDefined(s.ctrl) {
      return false;   // no game / HUD yet: the script sends it again
    }
    s.padKey = StringToName(pad);
    s.kbKey = StringToName(kb);
    s.ctrl.NdmKzRefresh();
    return true;
  }

  // the equipped Kerenzikov: any cyberware area, by its tag or its record name
  public static func FindKerenzikov(player: ref<GameObject>) -> ItemID {
    let none: ItemID;
    if !IsDefined(player) {
      return none;
    }
    let data: ref<EquipmentSystemPlayerData> = EquipmentSystem.GetData(player);
    if !IsDefined(data) {
      return none;
    }
    let areas: array<gamedataEquipmentArea>;
    ArrayPush(areas, gamedataEquipmentArea.NervousSystemCW);
    ArrayPush(areas, gamedataEquipmentArea.SystemReplacementCW);
    ArrayPush(areas, gamedataEquipmentArea.IntegumentarySystemCW);
    ArrayPush(areas, gamedataEquipmentArea.MusculoskeletalSystemCW);
    ArrayPush(areas, gamedataEquipmentArea.CardiovascularSystemCW);
    ArrayPush(areas, gamedataEquipmentArea.ArmsCW);
    ArrayPush(areas, gamedataEquipmentArea.LegsCW);
    ArrayPush(areas, gamedataEquipmentArea.FrontalCortexCW);
    ArrayPush(areas, gamedataEquipmentArea.HandsCW);
    ArrayPush(areas, gamedataEquipmentArea.EyesCW);
    for area in areas {
      let n: Int32 = data.GetNumberOfSlots(area, true);
      let i: Int32 = 0;
      while i < n {
        let id: ItemID = data.GetItemInEquipSlot(area, i);
        if ItemID.IsValid(id) {
          let rec: ref<Item_Record> = TweakDBInterface.GetItemRecord(ItemID.GetTDBID(id));
          if (IsDefined(rec) && rec.TagsContains(n"Kerenzikov"))
            || StrContains(TDBID.ToStringDEBUG(ItemID.GetTDBID(id)), "Kerenzikov") {
            return id;
          }
        }
        i += 1;
      }
    }
    return none;
  }

}

@wrapMethod(HotkeysWidgetController)
protected cb func OnInitialize() -> Bool {
  let r: Bool = wrappedMethod();
  let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
  if IsDefined(s) {
    s.spawning = true;
  }
  let w: wref<inkWidget> = this.SpawnFromLocal(inkWidgetRef.Get(this.m_dpadHintsPanel), n"cyberware");
  if IsDefined(s) {
    s.spawning = false;
  }
  if IsDefined(w) {
    w.SetName(n"ndm_kerenzikov");
  }
  return r;
}

@addField(ChargedHotkeyItemCyberwareController)
public let ndmKz: Bool;

@addField(ChargedHotkeyItemCyberwareController)
public let ndmE: wref<inkWidget>;   // the prompt widgets, found once

@addField(ChargedHotkeyItemCyberwareController)
public let ndmLbRb: wref<inkWidget>;

@addField(ChargedHotkeyItemCyberwareController)
public let ndmStrip: wref<inkWidget>;

@addField(ChargedHotkeyItemCyberwareController)
public let ndmFound: Bool;

@wrapMethod(ChargedHotkeyItemCyberwareController)
protected cb func OnInitialize() -> Bool {
  let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
  let early: Bool = IsDefined(s) && s.spawning;
  if early {
    this.ndmKz = true;   // before the vanilla start, so it never sets up the Sandevistan here
  }
  let r: Bool = wrappedMethod();
  let name: CName = this.GetRootWidget().GetName();
  // a sync spawn starts the controller inside SpawnFromLocal (spawning still true, name not set yet); an async one
  // later, after the name is set
  if IsDefined(s) && (early || Equals(name, n"ndm_kerenzikov")) {
    this.ndmKz = true;
    s.ctrl = this;
    this.NdmKzPrompt(s);   // the LB + RB group goes at once, before the keys arrive
    this.NdmKzRefresh();
  }
  return r;
}

@wrapMethod(ChargedHotkeyItemCyberwareController)
protected func UpdateCurrentItem() -> Void {
  if this.ndmKz {
    this.NdmKzRefresh();
    return;
  }
  wrappedMethod();
}

@wrapMethod(ChargedHotkeyItemCyberwareController)
protected func ResolveState() -> Void {
  if this.ndmKz {
    let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
    this.GetRootWidget().SetState(IsDefined(s) && s.locked ? n"Unavailable" : n"Default");
    return;
  }
  wrappedMethod();
}

@addMethod(ChargedHotkeyItemCyberwareController)
public func NdmKzRefresh() -> Void {
  let s: ref<NpcDodgeDashKzHud> = NpcDodgeDashKzHud.Get();
  let id: ItemID = NpcDodgeDashKzHud.FindKerenzikov(this.GetPlayer());
  if !IsDefined(s) {
    return;
  }
  if !s.show || !ItemID.IsValid(id) || this.IsControllingDevice() || !IsDefined(this.m_inventoryManager) {
    this.GetRootWidget().SetVisible(false);
    return;
  }
  if this.m_currentItem.ID != id {
    this.m_currentItem = this.m_inventoryManager.GetItemDataFromIDInLoadout(id);
    this.m_currentItem.Quantity = 0;
    if IsDefined(this.m_hotkeyItemController) {
      this.m_hotkeyItemController.Setup(this.m_currentItem, ItemDisplayContext.DPAD_RADIAL);
    }
  }
  this.GetRootWidget().SetVisible(true);
  this.NdmKzPrompt(s);
  this.NdmKzCharge(s);
}

// the bar and the red (locked) state only: what changes while the charge refills
@addMethod(ChargedHotkeyItemCyberwareController)
public func NdmKzCharge(s: ref<NpcDodgeDashKzHud>) -> Void {
  this.m_currentProgress = s.charge;
  this.SetRechargeProgress(s.charge, false);
  this.GetRootWidget().SetState(s.locked ? n"Unavailable" : n"Default");
}

// The prompt under the icon. The cyberware slot's widget draws its own: buttonHints/LbRb (LB + RB icons and a plus,
// for a pad) and E (keyboard), swapped by the game for the device used last. Ours: the pad part is one icon with the
// mod's pad key (LB and the plus hidden), the keyboard part the mod's keyboard key. (Set as keys, as Custom
// Quickslots does: the slot's displays don't follow SetInputAction.)
@addMethod(ChargedHotkeyItemCyberwareController)
private func NdmFind(w: wref<inkWidget>, name: CName) -> wref<inkWidget> {
  if !IsDefined(w) {
    return null;
  }
  if Equals(w.GetName(), name) {
    return w;
  }
  let c: wref<inkCompoundWidget> = w as inkCompoundWidget;
  if IsDefined(c) {
    let n: Int32 = c.GetNumChildren();
    let i: Int32 = 0;
    while i < n {
      let r: wref<inkWidget> = this.NdmFind(c.GetWidgetByIndex(i), name);
      if IsDefined(r) {
        return r;
      }
      i += 1;
    }
  }
  return null;
}

// the first input display controller at or under w
@addMethod(ChargedHotkeyItemCyberwareController)
private func NdmDisplay(w: wref<inkWidget>) -> wref<inkInputDisplayController> {
  if !IsDefined(w) {
    return null;
  }
  let d: wref<inkInputDisplayController> = w.GetController() as inkInputDisplayController;
  if IsDefined(d) {
    return d;
  }
  let c: wref<inkCompoundWidget> = w as inkCompoundWidget;
  if IsDefined(c) {
    let n: Int32 = c.GetNumChildren();
    let i: Int32 = 0;
    while i < n {
      let r: wref<inkInputDisplayController> = this.NdmDisplay(c.GetWidgetByIndex(i));
      if IsDefined(r) {
        return r;
      }
      i += 1;
    }
  }
  return null;
}

@addMethod(ChargedHotkeyItemCyberwareController)
private func NdmSetKey(w: wref<inkWidget>, keyName: CName) -> Void {
  if !IsDefined(w) {
    return;
  }
  if !IsNameValid(keyName) {
    w.SetVisible(false);   // no key picked for this device
    return;
  }
  let d: wref<inkInputDisplayController> = this.NdmDisplay(w);
  if !IsDefined(d) {
    return;
  }
  d.SetInputAction(n"None");   // its built-in action would win over the key
  d.SetHoldIndicatorType(inkInputHintHoldIndicationType.Press);
  let v: Int32 = Cast<Int32>(EnumValueFromName(n"EInputKey", keyName));
  let data: inkInputKeyData;
  inkInputKeyData.SetInputKey(data, IntEnum<EInputKey>(v));
  inkInputKeyData.SetIsHoldInput(data, false);
  d.SetInputKey(data);
  w.SetVisible(true);
}

@addMethod(ChargedHotkeyItemCyberwareController)
private func NdmKzPrompt(s: ref<NpcDodgeDashKzHud>) -> Void {
  // one key icon (the slot's single-key E display) on both devices: the LB + RB group and its two-wide hold strip
  // go away (hiding only LB left RB off-centre in a two-button layout). The widgets are looked up once.
  if !this.ndmFound {
    this.ndmFound = true;
    let root: wref<inkWidget> = this.GetRootWidget();
    this.ndmLbRb = this.NdmFind(root, n"LbRb");
    this.ndmStrip = this.NdmFind(root, n"LbRbHoldIndicators");
    this.ndmE = this.NdmFind(root, n"E");
  }
  // (again each time, and see-through too: the game shows the group again on start-up / a device switch, by its
  // visibility only)
  if IsDefined(this.ndmLbRb) {
    this.ndmLbRb.SetVisible(false);
    this.ndmLbRb.SetOpacity(0.0);
  }
  if IsDefined(this.ndmStrip) {
    this.ndmStrip.SetVisible(false);
    this.ndmStrip.SetOpacity(0.0);
  }
  let p: ref<PlayerPuppet> = this.GetPlayer();
  let kbm: Bool = IsDefined(p) && p.PlayerLastUsedKBM();
  this.NdmSetKey(this.ndmE, kbm ? s.kbKey : s.padKey);
}
