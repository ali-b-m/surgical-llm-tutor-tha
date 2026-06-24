import math
import json
import numpy as np
from scipy.spatial.transform import Rotation as R


def load_flat_simulation_data_FemoralHeadResection(data):


    flat_data = {
        "user_question": data.get("UserSentence", ""),

        # Saw position and rotation
        "saw_pos_x": data["SawPosition"]["x"],
        "saw_pos_y": data["SawPosition"]["y"],
        "saw_pos_z": data["SawPosition"]["z"],
        "saw_rot_x": data["SawRotation"]["x"],
        "saw_rot_y": data["SawRotation"]["y"],
        "saw_rot_z": data["SawRotation"]["z"],

        # Target saw position and rotation
        "target_saw_pos_x": data["TargetSawPosition"]["x"],
        "target_saw_pos_y": data["TargetSawPosition"]["y"],
        "target_saw_pos_z": data["TargetSawPosition"]["z"],
        "target_saw_rot_x": data["TargetSawRotation"]["x"],
        "target_saw_rot_y": data["TargetSawRotation"]["y"],
        "target_saw_rot_z": data["TargetSawRotation"]["z"],

        # Saw plane
        "saw_plane_x": data["SawPlane"]["x"],
        "saw_plane_y": data["SawPlane"]["y"],
        "saw_plane_z": data["SawPlane"]["z"],

        # Target saw plane
        "target_saw_plane_x": data["TargetSawPlane"]["x"],
        "target_saw_plane_y": data["TargetSawPlane"]["y"],
        "target_saw_plane_z": data["TargetSawPlane"]["z"],

        # Differences
        "difference_to_correct_position": data["DifferenceToCorrectPosition"],
        "saw_planes_difference": data["SawPlanesDifference"],

        # Bone landmark positions
        "bone_head_pos_x": data["BoneHeadPosition"]["x"],
        "bone_head_pos_y": data["BoneHeadPosition"]["y"],
        "bone_head_pos_z": data["BoneHeadPosition"]["z"],
        "greater_trochanter_pos_x": data["BoneGreaterTrochanterPosition"]["x"],
        "greater_trochanter_pos_y": data["BoneGreaterTrochanterPosition"]["y"],
        "greater_trochanter_pos_z": data["BoneGreaterTrochanterPosition"]["z"],
        "lesser_trochanter_pos_x": data["BoneLesserTrochanterPosition"]["x"],
        "lesser_trochanter_pos_y": data["BoneLesserTrochanterPosition"]["y"],
        "lesser_trochanter_pos_z": data["BoneLesserTrochanterPosition"]["z"]
    }

    # Optionally add array entry points flattened (first N only if large)
    for i, pt in enumerate(data.get("ArrayEntryPoints", [])):
        flat_data[f"entry_point_{i}_x"] = pt["x"]
        flat_data[f"entry_point_{i}_y"] = pt["y"]
        flat_data[f"entry_point_{i}_z"] = pt["z"]

    return flat_data


def calculate_rotation_angle_FemoralHeadResection(data):
    angle_error_x_v = data["target_saw_rot_x"] - data["saw_rot_x"]
    angle_error_y_v = data["target_saw_rot_y"] - data["saw_rot_y"]
    angle_error_z_v = data["target_saw_rot_z"] - data["saw_rot_z"]

    return angle_error_x_v, angle_error_y_v, angle_error_z_v



def error_calculator_FemoralHeadResection(data):

    saw_x_error_v = data["entry_point_1_x"] - data["saw_pos_x"]
    saw_x_error_v = saw_x_error_v * 7
    saw_y_error_v = data["entry_point_1_y"] - data["saw_pos_y"]
    saw_y_error_v = saw_y_error_v * 7
    saw_z_error_v = data["entry_point_1_z"] - data["saw_pos_z"]
    saw_z_error_v = saw_z_error_v * 7
    saw_distance_v = math.sqrt((saw_x_error_v ** 2 + saw_y_error_v ** 2 + saw_z_error_v ** 2))

    return saw_x_error_v, saw_y_error_v, saw_z_error_v, saw_distance_v

def analyse_json_FemoralHeadResection(data):

    data_json = load_flat_simulation_data_FemoralHeadResection(data)

    saw_x_error, saw_y_error, saw_z_error, saw_distance = error_calculator_FemoralHeadResection(data_json)
    # rotation_info = calculate_rotation_alignment(data_json) ###### Saw Plan and ETC is useless. I will replace angle.
    # Saw Plan and ETC is useless. I will replace angle.
    angle_error_x, angle_error_y, angle_error_z = calculate_rotation_angle_FemoralHeadResection(data_json)

    return saw_x_error, saw_y_error, saw_z_error, saw_distance, angle_error_x, angle_error_y, angle_error_z


"""def calculate_rotation_alignment(data):
    # Create normal vectors
    saw_plane = np.array([
        data["saw_plane_x"],
        data["saw_plane_y"],
        data["saw_plane_z"]
    ])
    target_saw_plane = np.array([
        data["target_saw_plane_x"],
        data["target_saw_plane_y"],
        data["target_saw_plane_z"]
    ])
    # Normalize both vectors
    v1 = saw_plane / np.linalg.norm(saw_plane)
    v2 = target_saw_plane / np.linalg.norm(target_saw_plane)
    # print(v1,v2)
    # Compute angle between vectors (scalar)
    dot_product = np.clip(np.dot(v1, v2), -1.0, 1.0)
    angle_rad = np.arccos(dot_product)
    angle_deg_v = np.degrees(angle_rad)
    # Compute rotation axis
    axis = np.cross(v1, v2)
    axis_norm = np.linalg.norm(axis)
    if axis_norm < 1e-6:
        return {
            "total_angle_deg": 0.0,
            "dominant_axis": "none",
            "direction": "no rotation needed",
            "euler_breakdown": []
        }
    # Normalize axis and build rotation vector
    axis = axis / axis_norm
    rotvec = axis * angle_rad
    # Build rotation object and extract Euler angles
    rotation = R.from_rotvec(rotvec)
    euler_angles_deg = rotation.as_euler('xyz', degrees=True)  # Rotation order: X -> Y -> Z
    # Define helper to get direction
    def get_direction(angle):
        return "counter-clockwise" if angle > 0 else "clockwise" if angle < 0 else "none"

    # Format the Euler angle breakdown
    axis_labels = ["X", "Y", "Z"]
    euler_breakdown = [
        {
            "axis": axis_labels[i],
            "angle_deg": round(abs(euler_angles_deg[i]), 2),
            "direction": get_direction(euler_angles_deg[i])
        }
        for i in range(3)
    ]
    # Get dominant axis for single-axis interpretation (optional legacy)
    dominant_index = np.argmax(np.abs(axis))
    dominant_axis_v = axis_labels[dominant_index]
    direction_v = get_direction(axis[dominant_index])
    return {
        "total_angle_deg": round(angle_deg_v, 2),
        "dominant_axis": dominant_axis_v,
        "direction": direction_v,
        "euler_breakdown": euler_breakdown
    }"""


############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################
############################analyse_json_CupInsertion#################################

import math
import numpy as np


# -------------------- 1️⃣ Load and Flatten --------------------
def load_flat_simulation_data_CupInsertion(data):
    """Flatten JSON for Cup Insertion phase."""

    flat_data = {
        "user_question": data.get("UserSentence", ""),

        # Cup position and rotation
        "cup_pos_x": data["CupPosition"]["x"],
        "cup_pos_y": data["CupPosition"]["y"],
        "cup_pos_z": data["CupPosition"]["z"],
        "cup_rot_x": data["CupRotation"]["x"],
        "cup_rot_y": data["CupRotation"]["y"],
        "cup_rot_z": data["CupRotation"]["z"],

        # Target cup position and rotation
        "target_cup_pos_x": data["TargetCupPosition"]["x"],
        "target_cup_pos_y": data["TargetCupPosition"]["y"],
        "target_cup_pos_z": data["TargetCupPosition"]["z"],
        "target_cup_rot_x": data["TargetCupRotation"]["x"],
        "target_cup_rot_y": data["TargetCupRotation"]["y"],
        "target_cup_rot_z": data["TargetCupRotation"]["z"],

        # Bone reference (optional, for later use)
        "bone_pos_x": data["BonePosition"]["x"],
        "bone_pos_y": data["BonePosition"]["y"],
        "bone_pos_z": data["BonePosition"]["z"],
        "bone_rot_x": data["BoneRotation"]["x"],
        "bone_rot_y": data["BoneRotation"]["y"],
        "bone_rot_z": data["BoneRotation"]["z"]
    }

    return flat_data


# -------------------- 2️⃣ Positional Error --------------------
def error_calculator_CupInsertion(data):
    """
    Calculate translational difference between current and target cup positions.
    Scaled to centimeters (factor 7 same as first phase).
    """
    x_error = (data["target_cup_pos_x"] - data["cup_pos_x"]) * 7
    y_error = (data["target_cup_pos_y"] - data["cup_pos_y"]) * 7
    z_error = (data["target_cup_pos_z"] - data["cup_pos_z"]) * 7

    distance = math.sqrt(x_error**2 + y_error**2 + z_error**2)
    return x_error, y_error, z_error, distance


# -------------------- 3️⃣ Rotational Error --------------------
def calculate_rotation_angle_CupInsertion(data):
    """
    Compute difference in Euler rotation angles between cup and target.
    """
    angle_x_error = data["target_cup_rot_x"] - data["cup_rot_x"]
    angle_y_error = data["target_cup_rot_y"] - data["cup_rot_y"]
    angle_z_error = data["target_cup_rot_z"] - data["cup_rot_z"]

    return angle_x_error, angle_y_error, angle_z_error


# -------------------- 4️⃣ Main Combined Function --------------------
def analyse_json_CupInsertion(data):
    """
    Main entry for cup insertion analysis.
    Returns position errors (x,y,z,distance) and angular errors (x,y,z).
    """
    data_json = load_flat_simulation_data_CupInsertion(data)

    x_error, y_error, z_error, distance = error_calculator_CupInsertion(data_json)
    angle_x_error, angle_y_error, angle_z_error = calculate_rotation_angle_CupInsertion(data_json)

    return x_error, y_error, z_error, distance, angle_x_error, angle_y_error, angle_z_error





###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################
###########################StemInsertion#################################







import math
import numpy as np


# -------------------- 1️⃣ Load and Flatten --------------------
def load_flat_simulation_data_StemInsertion(data):
    """Flatten JSON for Stem Insertion phase."""

    flat_data = {
        "user_question": data.get("UserSentence", ""),

        # Stem position and rotation
        "stem_pos_x": data["StemPosition"]["x"],
        "stem_pos_y": data["StemPosition"]["y"],
        "stem_pos_z": data["StemPosition"]["z"],
        "stem_rot_x": data["StemRotation"]["x"],
        "stem_rot_y": data["StemRotation"]["y"],
        "stem_rot_z": data["StemRotation"]["z"],

        # Target stem pose
        "target_stem_pos_x": data["TargetStemPosition"]["x"],
        "target_stem_pos_y": data["TargetStemPosition"]["y"],
        "target_stem_pos_z": data["TargetStemPosition"]["z"],
        "target_stem_rot_x": data["TargetStemRotation"]["x"],
        "target_stem_rot_y": data["TargetStemRotation"]["y"],
        "target_stem_rot_z": data["TargetStemRotation"]["z"],

        # Bone information (optional)
        "bone_pos_x": data["BonePosition"]["x"],
        "bone_pos_y": data["BonePosition"]["y"],
        "bone_pos_z": data["BonePosition"]["z"],
        "bone_rot_x": data["BoneRotation"]["x"],
        "bone_rot_y": data["BoneRotation"]["y"],
        "bone_rot_z": data["BoneRotation"]["z"]
    }

    return flat_data


# -------------------- 2️⃣ Positional Error --------------------
def error_calculator_StemInsertion(data):
    """
    Compute translational error between stem and target positions.
    Scale by 7 for cm conversion (as before).
    """
    x_error = (data["target_stem_pos_x"] - data["stem_pos_x"]) * 7
    y_error = (data["target_stem_pos_y"] - data["stem_pos_y"]) * 7
    z_error = (data["target_stem_pos_z"] - data["stem_pos_z"]) * 7

    distance = math.sqrt(x_error**2 + y_error**2 + z_error**2)
    return x_error, y_error, z_error, distance


# -------------------- 3️⃣ Rotational Error --------------------
def calculate_rotation_angle_StemInsertion(data):
    """
    Compute Euler rotation differences between stem and target.
    """
    angle_x_error = data["target_stem_rot_x"] - data["stem_rot_x"]
    angle_y_error = data["target_stem_rot_y"] - data["stem_rot_y"]
    angle_z_error = data["target_stem_rot_z"] - data["stem_rot_z"]

    return angle_x_error, angle_y_error, angle_z_error


# -------------------- 4️⃣ Combined Function --------------------
def analyse_json_StemInsertion(data):
    """
    Main analysis entry for the stem insertion phase.
    Returns position errors (x,y,z,distance) and angular errors (x,y,z).
    """
    data_json = load_flat_simulation_data_StemInsertion(data)

    x_error, y_error, z_error, distance = error_calculator_StemInsertion(data_json)
    angle_x_error, angle_y_error, angle_z_error = calculate_rotation_angle_StemInsertion(data_json)

    return x_error, y_error, z_error, distance, angle_x_error, angle_y_error, angle_z_error







###########################Reaming###############################
###########################Reaming###############################
###########################Reaming###############################
###########################Reaming###############################
###########################Reaming###############################
###########################Reaming###############################
###########################Reaming###############################
###########################Reaming###############################






import math
import numpy as np


def load_flat_simulation_data_Reaming(data):
    """Flatten JSON for Reaming phase."""

    flat_data = {
        "user_question": data.get("UserSentence", ""),

        # Reamer position and rotation
        "reamer_pos_x": data["ReamerPosition"]["x"],
        "reamer_pos_y": data["ReamerPosition"]["y"],
        "reamer_pos_z": data["ReamerPosition"]["z"],
        "reamer_rot_x": data["ReamerRotation"]["x"],
        "reamer_rot_y": data["ReamerRotation"]["y"],
        "reamer_rot_z": data["ReamerRotation"]["z"],

        # Target position and rotation (note: comes as TargetStem in JSON)
        "target_pos_x": data["TargetStemPosition"]["x"],
        "target_pos_y": data["TargetStemPosition"]["y"],
        "target_pos_z": data["TargetStemPosition"]["z"],
        "target_rot_x": data["TargetStemRotation"]["x"],
        "target_rot_y": data["TargetStemRotation"]["y"],
        "target_rot_z": data["TargetStemRotation"]["z"],
    }

    return flat_data


def error_calculator_Reaming(data):
    """Compute positional difference between reamer and target."""
    x_error = (data["target_pos_x"] - data["reamer_pos_x"]) * 7
    y_error = (data["target_pos_y"] - data["reamer_pos_y"]) * 7
    z_error = (data["target_pos_z"] - data["reamer_pos_z"]) * 7
    distance = math.sqrt(x_error**2 + y_error**2 + z_error**2)
    return x_error, y_error, z_error, distance


def calculate_rotation_angle_Reaming(data):
    """Compute rotation difference between current and target reamer orientation."""
    angle_x_error = data["target_rot_x"] - data["reamer_rot_x"]
    angle_y_error = data["target_rot_y"] - data["reamer_rot_y"]
    angle_z_error = data["target_rot_z"] - data["reamer_rot_z"]
    return angle_x_error, angle_y_error, angle_z_error


def analyse_json_Reaming(data):
    """
    Main analysis entry for the reaming phase.
    Returns position errors (x,y,z,distance) and angular errors (x,y,z).
    """
    data_json = load_flat_simulation_data_Reaming(data)
    x_error, y_error, z_error, distance = error_calculator_Reaming(data_json)
    angle_x_error, angle_y_error, angle_z_error = calculate_rotation_angle_Reaming(data_json)
    return x_error, y_error, z_error, distance, angle_x_error, angle_y_error, angle_z_error






###########################Broaching###############################
###########################Broaching###############################
###########################Broaching###############################
###########################Broaching###############################
###########################Broaching###############################
###########################Broaching###############################





import math
import numpy as np


def load_flat_simulation_data_Broaching(data):
    """Flatten JSON for Broaching phase."""

    flat_data = {
        "user_question": data.get("UserSentence", ""),

        # Broacher position and rotation
        "broacher_pos_x": data["BroacherPosition"]["x"],
        "broacher_pos_y": data["BroacherPosition"]["y"],
        "broacher_pos_z": data["BroacherPosition"]["z"],
        "broacher_rot_x": data["BroacherRotation"]["x"],
        "broacher_rot_y": data["BroacherRotation"]["y"],
        "broacher_rot_z": data["BroacherRotation"]["z"],

        # Target pose
        "target_broacher_pos_x": data["TargetBroacherPosition"]["x"],
        "target_broacher_pos_y": data["TargetBroacherPosition"]["y"],
        "target_broacher_pos_z": data["TargetBroacherPosition"]["z"],
        "target_broacher_rot_x": data["TargetBroacherRotation"]["x"],
        "target_broacher_rot_y": data["TargetBroacherRotation"]["y"],
        "target_broacher_rot_z": data["TargetBroacherRotation"]["z"],
    }

    return flat_data


def error_calculator_Broaching(data):
    """Compute positional error between broacher and target."""
    x_error = (data["target_broacher_pos_x"] - data["broacher_pos_x"]) * 7
    y_error = (data["target_broacher_pos_y"] - data["broacher_pos_y"]) * 7
    z_error = (data["target_broacher_pos_z"] - data["broacher_pos_z"]) * 7
    distance = math.sqrt(x_error**2 + y_error**2 + z_error**2)
    return x_error, y_error, z_error, distance


def calculate_rotation_angle_Broaching(data):
    """Compute Euler rotation differences for broacher alignment."""
    angle_x_error = data["target_broacher_rot_x"] - data["broacher_rot_x"]
    angle_y_error = data["target_broacher_rot_y"] - data["broacher_rot_y"]
    angle_z_error = data["target_broacher_rot_z"] - data["broacher_rot_z"]
    return angle_x_error, angle_y_error, angle_z_error


def analyse_json_Broaching(data):
    """
    Main analysis for Broaching phase.
    Returns positional (x,y,z,distance) and angular (x,y,z) errors.
    """
    data_json = load_flat_simulation_data_Broaching(data)
    x_error, y_error, z_error, distance = error_calculator_Broaching(data_json)
    angle_x_error, angle_y_error, angle_z_error = calculate_rotation_angle_Broaching(data_json)
    return x_error, y_error, z_error, distance, angle_x_error, angle_y_error, angle_z_error

