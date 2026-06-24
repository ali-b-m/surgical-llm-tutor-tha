from flask import Flask, request, jsonify
import os
import json
from datetime import datetime
from JSONAnalyser import analyse_json_FemoralHeadResection, analyse_json_CupInsertion, analyse_json_StemInsertion, analyse_json_Reaming, analyse_json_Broaching
from promptEngine import generate_instruction_text_FemoralHeadResection, generate_instruction_text_CupInsertion, generate_instruction_text_StemInsertion, generate_instruction_text_Reaming, generate_instruction_text_Broaching
from QuestionCleaner import clarify_and_route_question
from VectorBaseLLM import vectorBaseLLMFunc

app = Flask(__name__)
SAVE_DIR = "received_data2"
os.makedirs(SAVE_DIR, exist_ok=True)

@app.route("/submit", methods=["POST"])
def receive_json():
    try:
        data = request.get_json()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"submission_{timestamp}.json"
        filepath = os.path.join(SAVE_DIR, filename)
        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
        rounded_data = round_floats(data, digits=2)
        response = aiinstructor_router(rounded_data)


        print(f"✅ Saved: {filepath}")
        return jsonify({"status": "success", "file": filename, "response": response}), 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500


def round_floats(obj, digits=3):
    if isinstance(obj, float):
        return round(obj, digits)
    elif isinstance(obj, dict):
        return {k: round_floats(v, digits) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [round_floats(elem, digits) for elem in obj]
    else:
        return obj


def aiinstructor_router(datajson):
    phase = datajson.get("Phase", "FemoralHeadResection")
    if phase == "FemoralHeadResection":
        return aiinstructor_FemoralHeadResection(datajson)

    elif phase == "CupIncersion":
        return aiinstructor_CupInsertion(datajson)

    elif phase == "StemIncersion":
        return aiinstructor_StemInsertion(datajson)

    elif phase == "Reaming":
        return aiinstructor_Reaming(datajson)

    elif phase == "Broaching":
        return aiinstructor_Broaching(datajson)

    else:
        print(f"⚠️ Unknown Phase '{phase}' — using default handler.")





def aiinstructor_FemoralHeadResection(datajson):
    inputQ = datajson.get('UserSentence')
    print(inputQ)

    saw_x_error, saw_y_error, saw_z_error, saw_distance, angle_error_x, angle_error_y, angle_error_z = analyse_json_FemoralHeadResection(datajson)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    instruction_text = generate_instruction_text_FemoralHeadResection(saw_x_error, saw_y_error, saw_z_error, saw_distance,
                                                 angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(instruction_text)
    print("..................................................................................................................................................................................................................................")
    contextedQ = clarify_and_route_question(inputQ)
    print(inputQ)
    print(contextedQ)
    print(contextedQ['clarified_question'])
    print("..................................................................................................................................................................................................................................")
    Response_f = vectorBaseLLMFunc(currentphase=1, sceneDiscription=instruction_text, question=contextedQ['clarified_question'])
    print(Response_f)
    print("..................................................................................................................................................................................................................................")
    return Response_f

def aiinstructor_CupInsertion(datajson):
    inputQ = datajson.get('UserSentence')
    print(inputQ)

    saw_x_error, saw_y_error, saw_z_error, saw_distance, angle_error_x, angle_error_y, angle_error_z = analyse_json_CupInsertion(datajson)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    instruction_text = generate_instruction_text_CupInsertion(saw_x_error, saw_y_error, saw_z_error, saw_distance,
                                                 angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(instruction_text)
    print("..................................................................................................................................................................................................................................")
    contextedQ = clarify_and_route_question(inputQ)
    print(inputQ)
    print(contextedQ)
    print(contextedQ['clarified_question'])
    print("..................................................................................................................................................................................................................................")
    Response_f = vectorBaseLLMFunc(currentphase=3, sceneDiscription=instruction_text, question=contextedQ['clarified_question'])
    print(Response_f)
    print("..................................................................................................................................................................................................................................")
    return Response_f
def aiinstructor_StemInsertion(datajson):
    inputQ = datajson.get('UserSentence')
    print(inputQ)

    saw_x_error, saw_y_error, saw_z_error, saw_distance, angle_error_x, angle_error_y, angle_error_z = analyse_json_StemInsertion(datajson)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    instruction_text = generate_instruction_text_StemInsertion(saw_x_error, saw_y_error, saw_z_error, saw_distance,
                                                 angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(instruction_text)
    print("..................................................................................................................................................................................................................................")
    contextedQ = clarify_and_route_question(inputQ)
    print(inputQ)
    print(contextedQ)
    print(contextedQ['clarified_question'])
    print("..................................................................................................................................................................................................................................")
    Response_f = vectorBaseLLMFunc(currentphase=5, sceneDiscription=instruction_text, question=contextedQ['clarified_question'])
    print(Response_f)
    print("..................................................................................................................................................................................................................................")
    return Response_f
def aiinstructor_Reaming(datajson):
    inputQ = datajson.get('UserSentence')
    print(inputQ)

    saw_x_error, saw_y_error, saw_z_error, saw_distance, angle_error_x, angle_error_y, angle_error_z = analyse_json_Reaming(datajson)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    instruction_text = generate_instruction_text_Reaming(saw_x_error, saw_y_error, saw_z_error, saw_distance,
                                                 angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(instruction_text)
    print("..................................................................................................................................................................................................................................")
    contextedQ = clarify_and_route_question(inputQ)
    print(inputQ)
    print(contextedQ)
    print(contextedQ['clarified_question'])
    print("..................................................................................................................................................................................................................................")
    Response_f = vectorBaseLLMFunc(currentphase=2, sceneDiscription=instruction_text, question=contextedQ['clarified_question'])
    print(Response_f)
    print("..................................................................................................................................................................................................................................")
    return Response_f
def aiinstructor_Broaching(datajson):
    inputQ = datajson.get('UserSentence')
    print(inputQ)

    saw_x_error, saw_y_error, saw_z_error, saw_distance, angle_error_x, angle_error_y, angle_error_z = analyse_json_Broaching(datajson)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    instruction_text = generate_instruction_text_Broaching(saw_x_error, saw_y_error, saw_z_error, saw_distance,
                                                 angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(saw_x_error, saw_y_error, saw_z_error, saw_distance, "\n", angle_error_x, angle_error_y, angle_error_z)
    print("..................................................................................................................................................................................................................................")
    print(instruction_text)
    print("..................................................................................................................................................................................................................................")
    contextedQ = clarify_and_route_question(inputQ)
    print(inputQ)
    print(contextedQ)
    print(contextedQ['clarified_question'])
    print("..................................................................................................................................................................................................................................")
    Response_f = vectorBaseLLMFunc(currentphase=4, sceneDiscription=instruction_text, question=contextedQ['clarified_question'])
    print(Response_f)
    print("..................................................................................................................................................................................................................................")
    return Response_f

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
