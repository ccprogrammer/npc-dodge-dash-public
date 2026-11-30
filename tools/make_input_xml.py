# Writes r6/input/!NpcDodgeDash.xml: one action per key the CET window can pick (the script listens to the picked
# controller button and keyboard / mouse key only), plus the existing layout (Dodge on RB / Mouse 4 / Left Ctrl,
# grenade / throw body / quickhack panel moved from RB to B).   python -I make_input_xml.py <out.xml> <keys.lua>
import sys

PAD = [('RB', 'IK_Pad_RightShoulder'), ('B / Circle', 'IK_Pad_B_CIRCLE')]
# every keyboard / mouse key the window can bind (label, game key, ImGui key names to catch a press with)
KB = [('Mouse 4', 'IK_Mouse4', 'm3'), ('Mouse 5', 'IK_Mouse5', 'm4'), ('Middle mouse', 'IK_MiddleMouse', 'm2'),
      ('Left Alt', 'IK_Alt', 'LeftAlt'), ('Left Ctrl', 'IK_LControl', 'LeftCtrl'), ('Right Ctrl', 'IK_RControl', 'RightCtrl'),
      ('Left Shift', 'IK_LShift', 'LeftShift'), ('Right Shift', 'IK_RShift', 'RightShift'),
      ('Caps Lock', 'IK_CapsLock', 'CapsLock'), ('Space', 'IK_Space', 'Space'), ('Tab', 'IK_Tab', 'Tab'),
      ('Enter', 'IK_Enter', 'Enter'), ('Backspace', 'IK_Backspace', 'Backspace')]
KB += [(c, 'IK_' + c, c) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']
KB += [(c, 'IK_' + c, '_' + c) for c in '0123456789']
KB += [('F%d' % i, 'IK_F%d' % i, 'F%d' % i) for i in range(1, 13)]
KB += [('Insert', 'IK_Insert', 'Insert'), ('Delete', 'IK_Delete', 'Delete'), ('Home', 'IK_Home', 'Home'),
       ('End', 'IK_End', 'End'), ('Page Up', 'IK_PageUp', 'PageUp'), ('Page Down', 'IK_PageDown', 'PageDown'),
       ('Up', 'IK_Up', 'UpArrow'), ('Down', 'IK_Down', 'DownArrow'), ('Left', 'IK_Left', 'LeftArrow'),
       ('Right', 'IK_Right', 'RightArrow'), ('~', 'IK_Tilde', 'GraveAccent'), ('-', 'IK_Minus', 'Minus'),
       ('=', 'IK_Equals', 'Equal'), ('[', 'IK_LeftBracket', 'LeftBracket'), (']', 'IK_RightBracket', 'RightBracket'),
       ('Backslash', 'IK_Backslash', 'Backslash'), (';', 'IK_Semicolon', 'Semicolon'),
       ("'", 'IK_SingleQuote', 'Apostrophe'), (',', 'IK_Comma', 'Comma'), ('.', 'IK_Period', 'Period'),
       ('/', 'IK_Slash', 'Slash'), ('Num *', 'IK_NumStar', 'KeypadMultiply'), ('Num +', 'IK_NumPlus', 'KeypadAdd'),
       ('Num -', 'IK_NumMinus', 'KeypadSubtract'), ('Num .', 'IK_NumPeriod', 'KeypadDecimal'),
       ('Num /', 'IK_NumSlash', 'KeypadDivide')]


def act(ik):
    return 'NpcKey_' + ik[3:]


out = sys.argv[1]
L = ['<?xml version="1.0"?>', '<bindings>', '    <!--',
     '        NPC Dodge Dash. One key (picked in the CET window, controller and keyboard / mouse separately):',
     '        hold = NPC Kerenzikov dodges, tap = Sandevistan dash. Every key the window offers has its own action',
     '        below; the script listens to the picked ones only. Default: RB / Mouse 4.',
     '        Controller: grenade / gadget, throw body, quickhack panel and the game\'s dodge are on both RB and B here;',
     '        the script lets the button that owns them in the chosen layout through (Use RB / R1 for dodge on: RB = the',
     '        mod\'s key, grenade etc. on B; off: the game\'s own layout, the mod\'s key on B).',
     '        The whole vanilla Locomotion context is listed so Dodge points at this file\'s mapping.',
     '    -->', '    <context name="Locomotion" >', '        <include name="MovementActions" />']
for a, m in [('Jump', 'Jump_Button'), ('Sprint', 'Sprint_Button'), ('ToggleSprint', 'ToggleSprint_Button'),
             ('ToggleWalk', 'ToggleWalk_Button'), ('Crouch', 'Crouch_Button'), ('ToggleCrouch', 'ToggleCrouch_Button'),
             ('Dodge', 'NpcDodgeDashDodge_Button'), ('UI_FakeDodge', 'UI_Fake_Dodge'),
             ('DodgeForward', 'DodgeForward_Button'), ('DodgeRight', 'DodgeRight_Button'),
             ('DodgeBack', 'DodgeBack_Button'), ('DodgeLeft', 'DodgeLeft_Button'), ('Dive', 'Dive_Button')]:
    L.append('        <action name="%s" map="%s" />' % (a, m))
L.append('        <action name="NpcGadgetHint" map="NpcGadgetHint_Button" />')
for ik in [k[1] for k in PAD] + [k[1] for k in KB]:
    L.append('        <action name="%s" map="%s_Button" />' % (act(ik), act(ik)))
L.append('    </context>')
L.append('')
L.append('    <!-- the pickable keys, one action each -->')
for ik in [k[1] for k in PAD] + [k[1] for k in KB]:
    L.append('    <mapping name="%s_Button" type="Button" >' % act(ik))
    L.append('        <button id="%s" />' % ik)
    L.append('    </mapping>')
L += ['',
      '    <!-- Dodge (the game\'s): RB and B for the pad (the script picks per layout), Left Ctrl (the picked key has its own action) -->',
      '    <mapping name="NpcDodgeDashDodge_Button" type="Button" >',
      '        <button id="IK_Pad_RightShoulder" />',
      '        <button id="IK_Pad_B_CIRCLE" />',
      '        <button id="IK_LControl" overridableUI="dodgeDash" />',
      '    </mapping>', '',
      '    <!-- HUD only: the grenade slot button hint in the RB layout (grenade on B); nothing listens to it -->',
      '    <mapping name="NpcGadgetHint_Button" type="Button" >',
      '        <button id="IK_Pad_B_CIRCLE" />',
      '        <button id="IK_MiddleMouse" />',
      '    </mapping>', '',
      '    <!-- Grenade / gadget, throw body, quickhack panel: RB and B for the pad (the script picks per layout) -->',
      '    <mapping name="CombatGadget_Button" type="Button" >',
      '        <button id="IK_Pad_RightShoulder" />',
      '        <button id="IK_Pad_B_CIRCLE" />',
      '        <button id="IK_MiddleMouse" overridableUI="combatGadget"/>',
      '    </mapping>', '',
      '    <mapping name="ThrowNPC_Button" type="Button" >',
      '        <button id="IK_Pad_RightShoulder" />',
      '        <button id="IK_Pad_B_CIRCLE" />',
      '        <button id="IK_MiddleMouse" overridableUI="combatGadget"/>',
      '    </mapping>', '',
      '    <mapping name="OpenQuickHackPanel_Button" type="Button" >',
      '        <button id="IK_Pad_RightShoulder" />',
      '        <button id="IK_Pad_B_CIRCLE" />',
      '        <button id="IK_F" overridableUI="selectChoice"/>',
      '    </mapping>', '</bindings>', '']
open(out, 'w', newline='\n').write('\n'.join(L))
# keys.lua for the script: { label, action, ImGui key } per bindable key
q = lambda t: '"' + t.replace(chr(92), chr(92) * 2).replace('"', chr(92) + '"') + '"'
lua = ['-- generated by tools/make_input_xml.py: the keyboard / mouse keys the dodge key can be bound to',
       '-- { label, input action (r6/input/!NpcDodgeDash.xml), ImGui key to catch a press with (m2..m4 = mouse) }',
       'return {']
for n, ik, im in KB:
    lua.append('    { %s, %s, %s },' % (q(n), q(act(ik)), q(im)))
lua.append('}')
open(sys.argv[2], 'w', newline='\n').write('\n'.join(lua) + '\n')
print(len(KB), 'keys')
