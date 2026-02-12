def detect_pigs(model, frame, conf):
    results = model(frame, conf=conf)[0]
    pigs = []

    if results.boxes is None:
        return pigs

    for box in results.boxes:
        x, y, bw, bh = box.xywh[0].cpu().numpy()
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()

        pigs.append({
            "center": (int(x), int(y)),
            "bh": bh,
            "xyxy": (int(x1), int(y1), int(x2), int(y2))
        })

    return pigs
