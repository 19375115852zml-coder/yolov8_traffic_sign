import argparse
import csv
import json
from pathlib import Path

from ultralytics import YOLO

#  cd ultralytics

#   python profile_experiment.py \
#     --weights runs/yolov8n_spd_p2_ema/weights/best.pt \
def default_output_path(weights):
    weights = Path(weights)
    if weights.parent.name == "weights":
        return weights.parent.parent / "profile_summary.csv"
    return weights.with_suffix(".profile.csv")


def main(opt):
    model = YOLO(opt.weights)
    layers, params, gradients, gflops = model.info(imgsz=opt.imgsz)

    metrics = model.val(
        data=opt.data,
        imgsz=opt.imgsz,
        batch=opt.batch,
        device=opt.device,
        split=opt.split,
        plots=opt.plots,
        save_json=opt.save_json,
        project=opt.project,
        name=opt.name,
    )

    speed = getattr(metrics, "speed", {}) or {}
    results = getattr(metrics, "results_dict", {}) or {}
    preprocess = float(speed.get("preprocess", 0.0))
    inference = float(speed.get("inference", 0.0))
    loss = float(speed.get("loss", 0.0))
    postprocess = float(speed.get("postprocess", 0.0))
    total = preprocess + inference + postprocess

    row = {
        "weights": opt.weights,
        "data": opt.data,
        "imgsz": opt.imgsz,
        "batch": opt.batch,
        "device": opt.device,
        "layers": layers,
        "parameters": params,
        "gradients": gradients,
        "GFLOPs": round(float(gflops), 3),
        "precision": results.get("metrics/precision(B)", ""),
        "recall": results.get("metrics/recall(B)", ""),
        "mAP50": results.get("metrics/mAP50(B)", ""),
        "mAP50-95": results.get("metrics/mAP50-95(B)", ""),
        "fitness": results.get("fitness", ""),
        "speed_preprocess_ms": round(preprocess, 4),
        "speed_inference_ms": round(inference, 4),
        "speed_loss_ms": round(loss, 4),
        "speed_postprocess_ms": round(postprocess, 4),
        "speed_total_ms": round(total, 4),
        "FPS_inference_only": round(1000.0 / inference, 3) if inference > 0 else "",
        "FPS_end_to_end": round(1000.0 / total, 3) if total > 0 else "",
    }

    output = Path(opt.output) if opt.output else default_output_path(opt.weights)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row))
        writer.writeheader()
        writer.writerow(row)

    json_output = output.with_suffix(".json")
    json_output.write_text(json.dumps(row, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved profile summary to {output}")
    print(f"Saved profile summary to {json_output}")


def parse_opt():
    parser = argparse.ArgumentParser()
    parser.add_argument("--weights", type=str, required=True, help="path to best.pt or last.pt")
    parser.add_argument("--data", type=str, required=True, help="dataset yaml path")
    parser.add_argument("--imgsz", type=int, default=640, help="validation image size")
    parser.add_argument("--batch", type=int, default=32, help="validation batch size")
    parser.add_argument("--device", type=str, default="0", help="cuda device, i.e. 0 or cpu")
    parser.add_argument("--split", type=str, default="val", help="dataset split")
    parser.add_argument("--project", type=str, default="runs/profile", help="validation save project")
    parser.add_argument("--name", type=str, default="exp", help="validation save name")
    parser.add_argument("--output", type=str, default="", help="output csv path")
    parser.add_argument("--plots", action="store_true", help="save validation plots")
    parser.add_argument("--save-json", action="store_true", help="save COCO json predictions")
    return parser.parse_args()


if __name__ == "__main__":
    main(parse_opt())
