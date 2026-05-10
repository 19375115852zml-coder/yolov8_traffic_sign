import argparse

# sys.path.append('/root/ultralyticsPro/') # Path 以Autodl为例

from ultralytics import YOLO


def str2bool(v):
    if isinstance(v, bool):
        return v
    v = v.lower()
    if v in {'true', '1', 'yes', 'y'}:
        return True
    if v in {'false', '0', 'no', 'n'}:
        return False
    raise argparse.ArgumentTypeError('Boolean value expected.')


def main(opt):
    model = YOLO(opt.cfg)
    if opt.weights:
        model.load(opt.weights)

    model.info()

    results = model.train(data=opt.data,  # 训练参数均可以重新设置
                          epochs=opt.epochs,
                          imgsz=opt.imgsz,
                          workers=opt.workers,
                          batch=opt.batch,
                          device=opt.device,
                          project=opt.project,
                          name=opt.name,
                          save=True,
                          save_period=opt.save_period,
                          plots=True,
                          amp=True,
                          cache=True,
                          iou_type=opt.iou_type,
                          inner_ratio=opt.inner_ratio,
                          )

def parse_opt(known=False):
    parser = argparse.ArgumentParser()
    parser.add_argument('--cfg', '--model', dest='cfg', type=str, default='ultralytics/cfg/models/v8/yolov8.yaml',
                        help='model yaml path')
    parser.add_argument('--weights', type=str, default='ultralytics/yolov8n.pt', help='pretrained weights path')
    parser.add_argument('--data', type=str, default='autodl-tmp/mydata/YOLOv8_TT100K.yaml', help='dataset yaml path')
    parser.add_argument('--epochs', type=int, default=300, help='number of epochs')
    parser.add_argument('--imgsz', type=int, default=640, help='train image size')
    parser.add_argument('--workers', type=int, default=8, help='number of dataloader workers')
    parser.add_argument('--batch', type=int, default=2, help='batch size')
    parser.add_argument('--device', type=str, default='', help='cuda device, i.e. 0 or cpu')
    parser.add_argument('--project', type=str, default='runs/TT100K_baseline', help='save results to project/name')
    parser.add_argument('--name', type=str, default='yolov8n', help='experiment name')
    parser.add_argument('--save-period', type=int, default=10, help='save checkpoint every x epochs, disabled if -1')
    parser.add_argument('--amp', type=str2bool, default=True, help='enable Automatic Mixed Precision training')
    parser.add_argument('--iou_type', type=str, default='ciou', choices=('ciou', 'inner_ciou'),
                        help='bbox regression IoU type')
    parser.add_argument('--inner_ratio', type=float, default=0.7,
                        help='inner box scale ratio used when --iou_type inner_ciou')

    opt = parser.parse_known_args()[0] if known else parser.parse_args()
    return opt

if __name__ == "__main__":
    opt = parse_opt()
    main(opt)
