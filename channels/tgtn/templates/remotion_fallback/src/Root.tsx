// Mặc định chỉ khổ 9:16 ("Short"). Khổ 16:9 ("Wide") chỉ thêm khi chủ kênh yêu cầu, và phải bố trí lại cảnh cho khung ngang.
import React from "react";
import { Composition } from "remotion";
import { Ep16 as Ep, DUR } from "./EpMau_CaChua";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Short" component={Ep} durationInFrames={DUR} fps={30} width={1080} height={1920} />
  </>
);
