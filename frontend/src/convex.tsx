import { ConvexProvider, ConvexReactClient } from "convex/react";

const deploymentUrl = import.meta.env.VITE_CONVEX_URL || "https://compassionate-crab-427.eu-west-1.convex.cloud";
const convex = new ConvexReactClient(deploymentUrl);

export { convex };

export function ConvexWrapper({ children }: { children: React.ReactNode }) {
  return <ConvexProvider client={convex}>{children}</ConvexProvider>;
}
