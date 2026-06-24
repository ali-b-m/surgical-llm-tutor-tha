from typing import Optional

def describe_anatomical_correction_FemoralHeadResection(axis_label, value_cm):
    direction = ""
    amount = abs(value_cm)
    if axis_label == "X":
        direction = "move proximally" if value_cm > 0 else "move distally"
    elif axis_label == "Y":
        direction = "move anteriorly" if value_cm > 0 else "move posteriorly"
    elif axis_label == "Z":
        direction = "move medially" if value_cm > 0 else "move laterally"
    return f"{direction} by {amount:.1f} cm"


def describe_orientation_correction_FemoralHeadResection(axis_label, value_deg):
    direction = ""
    amount = abs(value_deg)
    if axis_label == "X":
        # <0 = rotate saw handle proximally, >0 = distally
        direction = "rotate saw handle proximally" if value_deg < 0 else "rotate saw handle distally"
    elif axis_label == "Y":
        # <0 = counterclockwise, >0 = clockwise
        direction = "rotate counterclockwise" if value_deg < 0 else "rotate clockwise"
    elif axis_label == "Z":
        # <0 = rotate anterior, >0 = posterior
        direction = "rotate anterior" if value_deg < 0 else "rotate posterior"
    return f"{direction} by {amount:.1f}°"


def default_expert_guidance_text_FemoralHeadResection():
    return (
        "You are far from the goal.\n"
        "Please reset and place the saw blade at the templated femoral neck osteotomy line:\n"
        "   • Position: on the femoral neck at the pre-planned cut level (commonly ~1–2 cm above the lesser trochanter),\n"
        "   • Orientation: perpendicular to the femoral neck axis, maintaining the planned femoral anteversion,\n"
        "   • Approach: rest the blade gently on bone before activating, keeping soft tissue protected.\n"
        "Follow your pre-operative template and local training protocol."
    )


def generate_instruction_text_FemoralHeadResection(
    saw_x_error, saw_y_error, saw_z_error, saw_distance,
    angle_error_x, angle_error_y, angle_error_z,
    pos_reset_threshold_cm: float = 6.0,
    angle_reset_threshold_deg: float = 40.0,
    expert_guidance: Optional[str] = None  # <-- changed here
) -> str:
    """
    - Positional errors are in cm; angles in degrees.
    - Triggers a reset message if any |pos| > pos_reset_threshold_cm or any |angle| > angle_reset_threshold_deg.
    """

    pos_exceeds = any(abs(v) > pos_reset_threshold_cm for v in (saw_x_error, saw_y_error, saw_z_error))
    ang_exceeds = any(abs(a) > angle_reset_threshold_deg for a in (angle_error_x, angle_error_y, angle_error_z))

    if pos_exceeds or ang_exceeds:
        guidance = expert_guidance if expert_guidance is not None else default_expert_guidance_text_FemoralHeadResection()
        return (
            "⚠️ Alignment Feedback\n"
            f"{guidance}\n"
            f"\n(You are currently ~{saw_distance:.1f} cm from the ideal entry point.)"
        )

    paragraph = (
        "The surgical saw is currently misaligned.\n"
        f"It is positioned approximately {saw_distance:.1f} cm away from the ideal entry point.\n"
        "To bring it into alignment, apply the following spatial and angular corrections:"
    )

    position_correction = (
        f"   • {describe_anatomical_correction_FemoralHeadResection('X', saw_x_error)}\n"
        f"   • {describe_anatomical_correction_FemoralHeadResection('Y', saw_y_error)}\n"
        f"   • {describe_anatomical_correction_FemoralHeadResection('Z', saw_z_error)}"
    )

    orientation_correction = (
        f"   • {describe_orientation_correction_FemoralHeadResection('X', angle_error_x)}\n"
        f"   • {describe_orientation_correction_FemoralHeadResection('Y', angle_error_y)}\n"
        f"   • {describe_orientation_correction_FemoralHeadResection('Z', angle_error_z)}"
    )

    return (
        "⚠️ Alignment Feedback\n"
        f"{paragraph}\n\n"
        f"📍 Positional Correction:\n{position_correction}\n\n"
        f"🔄 Orientation Correction:\n{orientation_correction}\n"
    )







####################################CupInsertion#####################################
####################################CupInsertion#####################################
####################################CupInsertion#####################################
####################################CupInsertion#####################################
####################################CupInsertion#####################################
####################################CupInsertion#####################################












from typing import Optional


def describe_anatomical_correction_CupInsertion(axis_label, value_cm):
    direction = ""
    amount = abs(value_cm)
    if axis_label == "X":
        direction = "move proximally" if value_cm > 0 else "move distally"
    elif axis_label == "Y":
        direction = "move anteriorly" if value_cm > 0 else "move posteriorly"
    elif axis_label == "Z":
        direction = "move medially" if value_cm > 0 else "move laterally"
    return f"{direction} by {amount:.1f} cm"


def describe_orientation_correction_CupInsertion(axis_label, value_deg):
    direction = ""
    amount = abs(value_deg)
    if axis_label == "X":
        # <0 = rotate cup proximally, >0 = distally
        direction = "rotate cup proximally" if value_deg < 0 else "rotate cup distally"
    elif axis_label == "Y":
        # <0 = counterclockwise, >0 = clockwise
        direction = "rotate counterclockwise" if value_deg < 0 else "rotate clockwise"
    elif axis_label == "Z":
        # <0 = rotate anterior, >0 = posterior
        direction = "rotate anterior" if value_deg < 0 else "rotate posterior"
    return f"{direction} by {amount:.1f}°"


def default_expert_guidance_text_CupInsertion():
    return (
        "You are far from the goal.\n"
        "Please reset and align the acetabular cup according to the surgical plan:\n"
        "   • Position: center the cup within the prepared acetabulum cavity,\n"
        "   • Orientation: maintain the planned abduction (~40°) and anteversion (~15°),\n"
        "   • Approach: ensure the rim is flush with the acetabular margin and stable before impaction.\n"
        "Follow the pre-operative template and alignment guide."
    )


def generate_instruction_text_CupInsertion(
    cup_x_error, cup_y_error, cup_z_error, cup_distance,
    angle_error_x, angle_error_y, angle_error_z,
    pos_reset_threshold_cm: float = 6.0,
    angle_reset_threshold_deg: float = 40.0,
    expert_guidance: Optional[str] = None
) -> str:
    """
    - Positional errors are in cm; angles in degrees.
    - Triggers a reset message if any |pos| > pos_reset_threshold_cm or any |angle| > angle_reset_threshold_deg.
    """

    pos_exceeds = any(abs(v) > pos_reset_threshold_cm for v in (cup_x_error, cup_y_error, cup_z_error))
    ang_exceeds = any(abs(a) > angle_reset_threshold_deg for a in (angle_error_x, angle_error_y, angle_error_z))

    if pos_exceeds or ang_exceeds:
        guidance = expert_guidance if expert_guidance is not None else default_expert_guidance_text_CupInsertion()
        return (
            "⚠️ Alignment Feedback\n"
            f"{guidance}\n"
            f"\n(You are currently ~{cup_distance:.1f} cm from the target cup position.)"
        )

    paragraph = (
        "The acetabular cup is currently misaligned.\n"
        f"It is positioned approximately {cup_distance:.1f} cm away from the target position.\n"
        "To bring it into alignment, apply the following spatial and angular corrections:"
    )

    position_correction = (
        f"   • {describe_anatomical_correction_CupInsertion('X', cup_x_error)}\n"
        f"   • {describe_anatomical_correction_CupInsertion('Y', cup_y_error)}\n"
        f"   • {describe_anatomical_correction_CupInsertion('Z', cup_z_error)}"
    )

    orientation_correction = (
        f"   • {describe_orientation_correction_CupInsertion('X', angle_error_x)}\n"
        f"   • {describe_orientation_correction_CupInsertion('Y', angle_error_y)}\n"
        f"   • {describe_orientation_correction_CupInsertion('Z', angle_error_z)}"
    )

    return (
        "⚠️ Alignment Feedback\n"
        f"{paragraph}\n\n"
        f"📍 Positional Correction:\n{position_correction}\n\n"
        f"🔄 Orientation Correction:\n{orientation_correction}\n"
    )









####################################StemInsertion#####################################
####################################StemInsertion#####################################
####################################StemInsertion#####################################
####################################StemInsertion#####################################
####################################StemInsertion#####################################
####################################StemInsertion#####################################








from typing import Optional


def describe_anatomical_correction_StemInsertion(axis_label, value_cm):
    direction = ""
    amount = abs(value_cm)
    if axis_label == "X":
        direction = "move proximally" if value_cm > 0 else "move distally"
    elif axis_label == "Y":
        direction = "move anteriorly" if value_cm > 0 else "move posteriorly"
    elif axis_label == "Z":
        direction = "move medially" if value_cm > 0 else "move laterally"
    return f"{direction} by {amount:.1f} cm"


def describe_orientation_correction_StemInsertion(axis_label, value_deg):
    direction = ""
    amount = abs(value_deg)
    if axis_label == "X":
        # <0 = rotate stem proximally, >0 = distally
        direction = "rotate stem proximally" if value_deg < 0 else "rotate stem distally"
    elif axis_label == "Y":
        # <0 = counterclockwise, >0 = clockwise
        direction = "rotate counterclockwise" if value_deg < 0 else "rotate clockwise"
    elif axis_label == "Z":
        # <0 = rotate anterior, >0 = posterior
        direction = "rotate anterior" if value_deg < 0 else "rotate posterior"
    return f"{direction} by {amount:.1f}°"


def default_expert_guidance_text_StemInsertion():
    return (
        "You are far from the goal.\n"
        "Please reset and align the femoral stem according to the surgical plan:\n"
        "   • Position: insert the stem along the prepared femoral canal, ensuring proper depth and alignment with the mechanical axis,\n"
        "   • Orientation: maintain the planned anteversion (~15°) and avoid varus/valgus tilt,\n"
        "   • Approach: advance the stem gently, keeping cortical contact and avoiding excessive impaction.\n"
        "Confirm stability and alignment relative to the femoral shaft before proceeding."
    )


def generate_instruction_text_StemInsertion(
    stem_x_error, stem_y_error, stem_z_error, stem_distance,
    angle_error_x, angle_error_y, angle_error_z,
    pos_reset_threshold_cm: float = 6.0,
    angle_reset_threshold_deg: float = 40.0,
    expert_guidance: Optional[str] = None
) -> str:
    """
    - Positional errors are in cm; angles in degrees.
    - Triggers a reset message if any |pos| > pos_reset_threshold_cm or |angle| > angle_reset_threshold_deg.
    """

    pos_exceeds = any(abs(v) > pos_reset_threshold_cm for v in (stem_x_error, stem_y_error, stem_z_error))
    ang_exceeds = any(abs(a) > angle_reset_threshold_deg for a in (angle_error_x, angle_error_y, angle_error_z))

    if pos_exceeds or ang_exceeds:
        guidance = expert_guidance if expert_guidance is not None else default_expert_guidance_text_StemInsertion()
        return (
            "⚠️ Alignment Feedback\n"
            f"{guidance}\n"
            f"\n(You are currently ~{stem_distance:.1f} cm from the target stem position.)"
        )

    paragraph = (
        "The femoral stem is currently misaligned.\n"
        f"It is positioned approximately {stem_distance:.1f} cm away from the target position.\n"
        "To achieve proper alignment, apply the following spatial and angular corrections:"
    )

    position_correction = (
        f"   • {describe_anatomical_correction_StemInsertion('X', stem_x_error)}\n"
        f"   • {describe_anatomical_correction_StemInsertion('Y', stem_y_error)}\n"
        f"   • {describe_anatomical_correction_StemInsertion('Z', stem_z_error)}"
    )

    orientation_correction = (
        f"   • {describe_orientation_correction_StemInsertion('X', angle_error_x)}\n"
        f"   • {describe_orientation_correction_StemInsertion('Y', angle_error_y)}\n"
        f"   • {describe_orientation_correction_StemInsertion('Z', angle_error_z)}"
    )

    return (
        "⚠️ Alignment Feedback\n"
        f"{paragraph}\n\n"
        f"📍 Positional Correction:\n{position_correction}\n\n"
        f"🔄 Orientation Correction:\n{orientation_correction}\n"
    )








####################################Reaming#################################
####################################Reaming#################################
####################################Reaming#################################
####################################Reaming#################################
####################################Reaming#################################
####################################Reaming#################################
####################################Reaming#################################
####################################Reaming#################################






from typing import Optional


def describe_anatomical_correction_Reaming(axis_label, value_cm):
    direction = ""
    amount = abs(value_cm)
    if axis_label == "X":
        direction = "move proximally" if value_cm > 0 else "move distally"
    elif axis_label == "Y":
        direction = "move anteriorly" if value_cm > 0 else "move posteriorly"
    elif axis_label == "Z":
        direction = "move medially" if value_cm > 0 else "move laterally"
    return f"{direction} by {amount:.1f} cm"


def describe_orientation_correction_Reaming(axis_label, value_deg):
    direction = ""
    amount = abs(value_deg)
    if axis_label == "X":
        # <0 = rotate reamer proximally, >0 = distally
        direction = "rotate reamer proximally" if value_deg < 0 else "rotate reamer distally"
    elif axis_label == "Y":
        # <0 = counterclockwise, >0 = clockwise
        direction = "rotate counterclockwise" if value_deg < 0 else "rotate clockwise"
    elif axis_label == "Z":
        # <0 = rotate anterior, >0 = posterior
        direction = "rotate anterior" if value_deg < 0 else "rotate posterior"
    return f"{direction} by {amount:.1f}°"


def default_expert_guidance_text_Reaming():
    return (
        "You are far from the goal.\n"
        "Please reset and align the reamer with the acetabular axis before proceeding:\n"
        "   • Position: center the reamer head within the acetabulum,\n"
        "   • Orientation: maintain planned abduction (~40°) and anteversion (~15°),\n"
        "   • Approach: apply steady pressure and smooth rotation without excessive depth.\n"
        "Ensure the reamed cavity is concentric and matches the templated acetabular orientation."
    )


def generate_instruction_text_Reaming(
    reamer_x_error, reamer_y_error, reamer_z_error, reamer_distance,
    angle_error_x, angle_error_y, angle_error_z,
    pos_reset_threshold_cm: float = 6.0,
    angle_reset_threshold_deg: float = 40.0,
    expert_guidance: Optional[str] = None
) -> str:
    """
    - Positional errors are in cm; angles in degrees.
    - Triggers a reset message if any |pos| > pos_reset_threshold_cm or |angle| > angle_reset_threshold_deg.
    """

    pos_exceeds = any(abs(v) > pos_reset_threshold_cm for v in (reamer_x_error, reamer_y_error, reamer_z_error))
    ang_exceeds = any(abs(a) > angle_reset_threshold_deg for a in (angle_error_x, angle_error_y, angle_error_z))

    if pos_exceeds or ang_exceeds:
        guidance = expert_guidance if expert_guidance is not None else default_expert_guidance_text_Reaming()
        return (
            "⚠️ Alignment Feedback\n"
            f"{guidance}\n"
            f"\n(You are currently ~{reamer_distance:.1f} cm from the target reamer position.)"
        )

    paragraph = (
        "The reamer is slightly misaligned.\n"
        f"It is approximately {reamer_distance:.1f} cm away from the planned position.\n"
        "Apply the following spatial and angular corrections to align the reamer accurately:"
    )

    position_correction = (
        f"   • {describe_anatomical_correction_Reaming('X', reamer_x_error)}\n"
        f"   • {describe_anatomical_correction_Reaming('Y', reamer_y_error)}\n"
        f"   • {describe_anatomical_correction_Reaming('Z', reamer_z_error)}"
    )

    orientation_correction = (
        f"   • {describe_orientation_correction_Reaming('X', angle_error_x)}\n"
        f"   • {describe_orientation_correction_Reaming('Y', angle_error_y)}\n"
        f"   • {describe_orientation_correction_Reaming('Z', angle_error_z)}"
    )

    return (
        "⚠️ Alignment Feedback\n"
        f"{paragraph}\n\n"
        f"📍 Positional Correction:\n{position_correction}\n\n"
        f"🔄 Orientation Correction:\n{orientation_correction}\n"
    )







####################################Broaching#################################
####################################Broaching#################################
####################################Broaching#################################
####################################Broaching#################################
####################################Broaching#################################
####################################Broaching#################################
####################################Broaching#################################







from typing import Optional


def describe_anatomical_correction_Broaching(axis_label, value_cm):
    direction = ""
    amount = abs(value_cm)
    if axis_label == "X":
        direction = "move proximally" if value_cm > 0 else "move distally"
    elif axis_label == "Y":
        direction = "move anteriorly" if value_cm > 0 else "move posteriorly"
    elif axis_label == "Z":
        direction = "move medially" if value_cm > 0 else "move laterally"
    return f"{direction} by {amount:.1f} cm"


def describe_orientation_correction_Broaching(axis_label, value_deg):
    direction = ""
    amount = abs(value_deg)
    if axis_label == "X":
        # <0 = rotate broach proximally, >0 = distally
        direction = "rotate broach proximally" if value_deg < 0 else "rotate broach distally"
    elif axis_label == "Y":
        # <0 = counterclockwise, >0 = clockwise
        direction = "rotate counterclockwise" if value_deg < 0 else "rotate clockwise"
    elif axis_label == "Z":
        # <0 = rotate anterior, >0 = posterior
        direction = "rotate anterior" if value_deg < 0 else "rotate posterior"
    return f"{direction} by {amount:.1f}°"


def default_expert_guidance_text_Broaching():
    return (
        "You are far from the goal.\n"
        "Please reset and align the broach within the femoral canal:\n"
        "   • Position: advance the broach along the femoral axis to the templated depth,\n"
        "   • Orientation: maintain correct anteversion and avoid varus or valgus tilt,\n"
        "   • Technique: use gentle, controlled mallet strikes and ensure cortical contact throughout insertion.\n"
        "If excessive resistance occurs, reassess canal preparation or broach sizing."
    )


def generate_instruction_text_Broaching(
    broach_x_error, broach_y_error, broach_z_error, broach_distance,
    angle_error_x, angle_error_y, angle_error_z,
    pos_reset_threshold_cm: float = 6.0,
    angle_reset_threshold_deg: float = 40.0,
    expert_guidance: Optional[str] = None
) -> str:
    """
    - Positional errors are in cm; angles in degrees.
    - Triggers reset message if any |pos| > pos_reset_threshold_cm or |angle| > angle_reset_threshold_deg.
    """

    pos_exceeds = any(abs(v) > pos_reset_threshold_cm for v in (broach_x_error, broach_y_error, broach_z_error))
    ang_exceeds = any(abs(a) > angle_reset_threshold_deg for a in (angle_error_x, angle_error_y, angle_error_z))

    if pos_exceeds or ang_exceeds:
        guidance = expert_guidance if expert_guidance is not None else default_expert_guidance_text_Broaching()
        return (
            "⚠️ Alignment Feedback\n"
            f"{guidance}\n"
            f"\n(You are currently ~{broach_distance:.1f} cm from the target broach position.)"
        )

    paragraph = (
        "The broach is slightly misaligned.\n"
        f"It is approximately {broach_distance:.1f} cm away from the target position.\n"
        "To correct alignment, apply the following spatial and angular adjustments:"
    )

    position_correction = (
        f"   • {describe_anatomical_correction_Broaching('X', broach_x_error)}\n"
        f"   • {describe_anatomical_correction_Broaching('Y', broach_y_error)}\n"
        f"   • {describe_anatomical_correction_Broaching('Z', broach_z_error)}"
    )

    orientation_correction = (
        f"   • {describe_orientation_correction_Broaching('X', angle_error_x)}\n"
        f"   • {describe_orientation_correction_Broaching('Y', angle_error_y)}\n"
        f"   • {describe_orientation_correction_Broaching('Z', angle_error_z)}"
    )

    return (
        "⚠️ Alignment Feedback\n"
        f"{paragraph}\n\n"
        f"📍 Positional Correction:\n{position_correction}\n\n"
        f"🔄 Orientation Correction:\n{orientation_correction}\n"
    )
