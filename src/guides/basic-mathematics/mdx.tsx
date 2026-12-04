/**
 * The Basic Mathematics guide's components: its figures and interactive diagrams, written as JSX
 * straight into the content, plus the components its directives create (number lines, graphs,
 * area models, plane figures).
 */
import { AreaModel } from "./components/area-model";
import { DiagonalSquare } from "./components/diagonal-square";
import { Graph } from "./components/graph";
import { NumberLine } from "./components/number-line";
import { PlaneFigure } from "./components/plane-figure";
import {
  BoxDiagonal,
  CardTriangles,
  FenceWalk,
  TornCorners,
  PaperFold,
  CarpenterBoard,
  ClockHands,
  RailwayTrack,
} from "./components/illustrations";
import { NumberLineWalk } from "./components/interactive/walk";
import {
  InequalityScale,
  InequalityShift,
} from "./components/interactive/inequality-moves";
import { ReciprocalSlider } from "./components/interactive/reciprocal";
import { TriangleInequality } from "./components/interactive/triangle-inequality";
import { SolutionScanner } from "./components/interactive/solution-scanner";
import { GrowingSquare } from "./components/interactive/growing-square";
import { RectangleFence } from "./components/interactive/rectangle-fence";
import { ClockArithmetic } from "./components/interactive/clock";
import { RowsOfDots } from "./components/interactive/dots";
import { DotGrid } from "./components/interactive/dot-grid";
import { TwoLines } from "./components/interactive/two-lines";
import { SlopeExplorer } from "./components/interactive/slope";
import { FractionBars } from "./components/interactive/fraction-bars";
import { CompletingSquare } from "./components/interactive/completing-square";
import {
  ParabolaCrossings,
  ParabolaVertex,
} from "./components/interactive/parabola";
import { SegmentDistances } from "./components/interactive/segment-distances";
import { AngleTurn } from "./components/interactive/angle-turn";
import {
  GlobeTriangle,
  GreatCircles,
} from "./components/interactive/great-circles";
import { PythagorasSquares } from "./components/interactive/pythagoras-squares";
import {
  BisectorDistances,
  ShortestDistance,
} from "./components/interactive/bisector-distances";
import { Circumcircle } from "./components/interactive/circumcircle";
import {
  FrameBracing,
  TrussBridge,
} from "./components/isometry-illustrations/congruence";
import {
  GlideFootprints,
  Kaleidoscope,
} from "./components/isometry-illustrations/combining-moves";
import { TracingPaper } from "./components/isometry-illustrations/maps";
import {
  HingedDoor,
  PinnedSheet,
} from "./components/isometry-illustrations/isometries";
import {
  ConveyorBelt,
  HalfTurnCard,
} from "./components/isometry-illustrations/slides-and-turns";
import {
  RiverWalk,
  BilliardBank,
  MirrorLight,
} from "./components/isometry-illustrations/reflections";
import { SocksAndShoes } from "./components/isometry-illustrations/undoing-moves";
import {
  MattressPositions,
  Snowflake,
  FanAndHubcap,
} from "./components/isometry-illustrations/symmetry";
import { DilationZoom } from "./components/interactive/dilation-zoom";
import { TranslationSlide } from "./components/interactive/translation-slide";
import { RotationTurn } from "./components/interactive/rotation-turn";
import { MirrorLine } from "./components/interactive/mirror-line";
import { RiverRoute } from "./components/interactive/river-route";
import { RigidOrNot } from "./components/interactive/rigid-or-not";
import { OrderMatters } from "./components/interactive/order-matters";
import { TwoMirrors } from "./components/interactive/two-mirrors";
import { PutItBack } from "./components/interactive/put-it-back";
import { TriangleFromSides } from "./components/interactive/triangle-from-sides";
import { SquareSymmetries } from "./components/interactive/square-symmetries";
import {
  ThreeCubes,
  PillarLoad,
  CrushedIce,
} from "./components/area-illustrations/volume";
import { SquareCube } from "./components/interactive/square-cube";
import { ZoomSquares } from "./components/interactive/zoom-squares";
import { DiscZoom } from "./components/interactive/disc-zoom";
import { PizzaCompare } from "./components/area-illustrations/scaling-areas";
import { GoatTether } from "./components/area-illustrations/disc-area";
import { InscribedPolygon } from "./components/interactive/inscribed-polygon";
import { StretchDisc } from "./components/interactive/stretch-disc";
import {
  WheelTrack,
  PizzaRearranged,
} from "./components/area-illustrations/circumference";
import { SlantedPlate } from "./components/area-illustrations/stretching";
import {
  LampShadow,
  PaperSizes,
  WindingRoad,
} from "./components/area-illustrations/scaling-lengths";
import { GridTriangle } from "./components/area-illustrations/grids";
import { ZoomLengths } from "./components/interactive/zoom-lengths";
import { CoordinatePlotter } from "./components/interactive/coordinate-plotter";
import { DistanceTriangle } from "./components/interactive/distance-triangle";
import { CircleEquation } from "./components/interactive/circle-equation";
import { RationalPoints } from "./components/interactive/rational-points";
import { GridReference } from "./components/coordinate-illustrations/coordinates";
import { DroneAndTaxi } from "./components/coordinate-illustrations/distance";
import { BuilderRope } from "./components/coordinate-illustrations/pythagorean-triples";
import {
  SpaceAxes,
  RoomDiagonal,
} from "./components/coordinate-illustrations/space";
import { ScalingSlider } from "./components/interactive/scaling-slider";
import { LengthDirection } from "./components/interactive/length-direction";
import { DroneSteps } from "./components/points-illustrations/space";
import { StepAdder } from "./components/interactive/step-adder";
import { RiverCrossing } from "./components/points-illustrations/adding-points";
import { HalfTurnPair } from "./components/interactive/half-turn-pair";
import { MoveExplorer } from "./components/interactive/move-explorer";
import { SpriteFrames } from "./components/points-illustrations/moves-as-formulas";
import { GridCount } from "./components/interactive/grid-count";
import { RayDirection } from "./components/interactive/ray-direction";
import { LineThroughPoints } from "./components/interactive/line-through-points";
import { SegmentSlider } from "./components/interactive/segment-slider";
import { CrossingPaths } from "./components/interactive/crossing-paths";
import { SkewLines } from "./components/lines-illustrations/space";
import { LineCircle } from "./components/interactive/line-circle";
import { PerpendicularFoot } from "./components/interactive/perpendicular-foot";
import { ChordTwoWays } from "./components/interactive/chord-two-ways";
import { RadianWrap } from "./components/interactive/radian-wrap";
import { TriangleRatios } from "./components/interactive/triangle-ratios";
import { UnitCircle } from "./components/interactive/unit-circle";
import { MirrorIdentity } from "./components/interactive/mirror-identity";
import { HalfSquare } from "./components/trig-illustrations/special-angles";
import { HalfEquilateral } from "./components/trig-illustrations/special-angles";
import { WaveTracer } from "./components/interactive/wave-tracer";
import { FerrisHeights } from "./components/trig-illustrations/graphs";
import { SineGraph } from "./components/trig-illustrations/graphs";
import { CosineGraph } from "./components/trig-illustrations/graphs";
import { SineRepeats } from "./components/trig-illustrations/graphs";
import { CosineShift } from "./components/trig-illustrations/graphs";
import { WaveSymmetry } from "./components/trig-illustrations/graphs";
import { WaveTaller } from "./components/trig-illustrations/graphs";
import { WaveSqueezed } from "./components/trig-illustrations/graphs";
import { WaveWidened } from "./components/trig-illustrations/graphs";
import { WaveSlid } from "./components/trig-illustrations/graphs";
import { TrigZeros } from "./components/trig-illustrations/graphs";
import { TangentLine } from "./components/interactive/tangent-line";
import { TangentGraph } from "./components/trig-illustrations/tangent";
import { TriangleLaws } from "./components/interactive/triangle-laws";
import { RotateShape } from "./components/interactive/rotate-shape";
import { IdentityChecker } from "./components/interactive/identity-checker";
import { IdentityTree } from "./components/trig-illustrations/identity-tree";
import { HyperbolaTurn } from "./components/interactive/hyperbola-turn";
import { PizzaShares } from "./components/conic-illustrations/hyperbolas";
import { ProductBranches } from "./components/conic-illustrations/hyperbolas";
import { MovedProduct } from "./components/conic-illustrations/hyperbolas";
import { StandardHyperbola } from "./components/conic-illustrations/hyperbolas";
import { AsymptoteGap } from "./components/conic-illustrations/hyperbolas";
import { FocalDistances } from "./components/conic-illustrations/hyperbolas";
import { RadioStations } from "./components/conic-illustrations/hyperbolas";
import { GraphMover } from "./components/interactive/graph-mover";
import { SlideRight } from "./components/conic-illustrations/sliding-and-stretching";
import { StretchCircle } from "./components/conic-illustrations/sliding-and-stretching";
import { FlipParabola } from "./components/conic-illustrations/sliding-and-stretching";
import { TurnParabola } from "./components/conic-illustrations/sliding-and-stretching";
import { ParabolaFocus } from "./components/interactive/parabola-focus";
import { DishFocus } from "./components/conic-illustrations/focus-and-directrix";
import { EqualDistances } from "./components/conic-illustrations/focus-and-directrix";
import { ReflectionStep } from "./components/conic-illustrations/focus-and-directrix";
import { ParabolaTangent } from "./components/interactive/parabola-tangent";
import { FountainJets } from "./components/conic-illustrations/parabolas";
import { SlidParabola } from "./components/conic-illustrations/parabolas";
import { SameShape } from "./components/conic-illustrations/parabolas";
import { SidewaysParabola } from "./components/conic-illustrations/parabolas";
import { TangentOrVertical } from "./components/conic-illustrations/parabolas";
import { BallPath } from "./components/conic-illustrations/parabolas";
import { ConeSlices } from "./components/conic-illustrations/cone";
import { EccentricityDial } from "./components/interactive/eccentricity-dial";
import { EllipseString } from "./components/interactive/ellipse-string";
import { GardenerString } from "./components/conic-illustrations/ellipses";
import { StretchedCircle } from "./components/conic-illustrations/ellipses";
import { EllipseParts } from "./components/conic-illustrations/ellipses";
import { SlidEllipse } from "./components/conic-illustrations/ellipses";
import { EllipseFoci } from "./components/conic-illustrations/ellipses";
import { EllipseLines } from "./components/conic-illustrations/ellipses";
import { ConicSorter } from "./components/interactive/conic-sorter";
import { ShrinkingEllipse } from "./components/conic-illustrations/general-equation";
import { DegenerateCases } from "./components/conic-illustrations/general-equation";
import { TurnedEllipse } from "./components/conic-illustrations/general-equation";
import { TurnedHyperbola } from "./components/conic-illustrations/general-equation";
import { TurnedParabola } from "./components/conic-illustrations/general-equation";
import { RumourDoubling } from "./components/function-illustrations/logarithms";
import { EveryHeight } from "./components/function-illustrations/logarithms";
import { LogMirror } from "./components/function-illustrations/logarithms";
import { TeaCooling } from "./components/function-illustrations/the-number-e";
import { CarbonHalving } from "./components/function-illustrations/the-number-e";
import { LogChecker } from "./components/interactive/log-checker";
import { CompoundDial } from "./components/interactive/compound-dial";
import { FunctionMachine } from "./components/interactive/function-machine";
import { VerticalLineTest } from "./components/interactive/vertical-line-test";
import { VendingMachine } from "./components/function-illustrations/what-is-a-function";
import { ArrowDiagrams } from "./components/function-illustrations/what-is-a-function";
import { InverseArrows } from "./components/function-illustrations/what-is-a-function";
import { WeatherForecast } from "./components/function-illustrations/graphs-of-functions";
import { GraphShadows } from "./components/function-illustrations/graphs-of-functions";
import { CircleHalves } from "./components/function-illustrations/graphs-of-functions";
import { SignSketch } from "./components/function-illustrations/graphs-of-functions";
import { AbsoluteValueGraph } from "./components/function-illustrations/graphs-of-functions";
import { ReciprocalGraphs } from "./components/function-illustrations/graphs-of-functions";
import { FloorStaircase } from "./components/function-illustrations/graphs-of-functions";
import { RisingFalling } from "./components/function-illustrations/graphs-of-functions";
import { LakeReflection } from "./components/function-illustrations/moving-and-mirroring";
import { SlidV } from "./components/function-illustrations/moving-and-mirroring";
import { StretchedRoot } from "./components/function-illustrations/moving-and-mirroring";
import { EvenOddGraphs } from "./components/function-illustrations/moving-and-mirroring";
import { InverseMirror } from "./components/function-illustrations/moving-and-mirroring";
import { CardBox } from "./components/function-illustrations/polynomials";
import { BoxVolume } from "./components/function-illustrations/polynomials";
import { FunctionMover } from "./components/interactive/function-mover";
import { PolynomialRoots } from "./components/interactive/polynomial-roots";
import { SharingSweets } from "./components/function-illustrations/dividing-polynomials";
import { RationalNearLine } from "./components/function-illustrations/dividing-polynomials";
import { LineWithHole } from "./components/function-illustrations/dividing-polynomials";
import { PaperFolds } from "./components/function-illustrations/exponential-functions";
import { PowersOfTwoDots } from "./components/function-illustrations/exponential-functions";
import { DoubleAndHalve } from "./components/function-illustrations/exponential-functions";
import { ThreeBases } from "./components/function-illustrations/exponential-functions";
import { BacteriaDoubling } from "./components/function-illustrations/exponential-functions";
import { LongDivision } from "./components/interactive/long-division";
import { ExponentialBase } from "./components/interactive/exponential-base";
import { ArrowDiagram } from "./components/interactive/arrow-diagram";
import { CloakroomHooks } from "./components/mapping-illustrations/mappings";
import { MappingOrNot } from "./components/mapping-illustrations/mappings";
import { SquareStretch } from "./components/mapping-illustrations/mappings";
import { SquaringPreimage } from "./components/mapping-illustrations/mappings";
import { SharedHook } from "./components/mapping-illustrations/mappings";
import { TheatreSeats } from "./components/mapping-illustrations/one-to-one-and-onto";
import { ArrowTests } from "./components/mapping-illustrations/one-to-one-and-onto";
import { Pigeonholes } from "./components/mapping-illustrations/one-to-one-and-onto";
import { FivePoints } from "./components/mapping-illustrations/one-to-one-and-onto";
import { HotelRooms } from "./components/mapping-illustrations/one-to-one-and-onto";
import { OutShuffle } from "./components/mapping-illustrations/cycles";
import { OutShuffleLoops } from "./components/mapping-illustrations/cycles";
import { SevenLoops } from "./components/mapping-illustrations/cycles";
import { FourteenFifteen } from "./components/mapping-illustrations/swaps-and-sign";
import { GapColours } from "./components/mapping-illustrations/swaps-and-sign";
import { LoopCut } from "./components/mapping-illustrations/swaps-and-sign";
import { LoopsJoin } from "./components/mapping-illustrations/swaps-and-sign";
import { CycleViewer } from "./components/interactive/cycle-viewer";
import { SlidingPuzzle } from "./components/interactive/sliding-puzzle";
import { PlaylistLoop } from "./components/mapping-illustrations/repeating-a-mapping";
import { DoublingJumps } from "./components/mapping-illustrations/repeating-a-mapping";
import { TurnPowers } from "./components/mapping-illustrations/repeating-a-mapping";
import { CardMoves } from "./components/mapping-illustrations/permutations";
import { ComposeColumns } from "./components/mapping-illustrations/permutations";
import { CountingTree } from "./components/mapping-illustrations/permutations";
import { IterateMap } from "./components/interactive/iterate-map";
import { CardShuffle } from "./components/interactive/card-shuffle";
import { SparklerTrail } from "./components/mapping-illustrations/curves";
import { CuspCurve } from "./components/mapping-illustrations/curves";
import { CliffBall } from "./components/mapping-illustrations/curves";
import { PolarMapPicture } from "./components/mapping-illustrations/curves";
import { GiftWrap } from "./components/mapping-illustrations/combining-and-undoing";
import { PegChain } from "./components/mapping-illustrations/combining-and-undoing";
import { TicketArrows } from "./components/mapping-illustrations/combining-and-undoing";
import { CurveTracer } from "./components/interactive/curve-tracer";
import { UndoChain } from "./components/interactive/undo-chain";
import { LayerModels } from "./components/sum-illustrations/areas-and-volumes";
import { ParabolaStrips } from "./components/sum-illustrations/areas-and-volumes";
import { ConeStacks } from "./components/sum-illustrations/areas-and-volumes";
import { HalfBallStacks } from "./components/sum-illustrations/areas-and-volumes";
import { InsideTheCylinder } from "./components/sum-illustrations/areas-and-volumes";
import { RectangleSqueeze } from "./components/interactive/rectangle-squeeze";
import { BakeryReceipts } from "./components/determinant-illustrations/cramers-rule";
import { ReplacedColumn } from "./components/determinant-illustrations/cramers-rule";
import { FlatColumns } from "./components/determinant-illustrations/cramers-rule";
import { CramerSolver } from "./components/interactive/cramer-solver";
import { QuarterTurns } from "./components/complex-illustrations/polar-form";
import { TurnThenZoom } from "./components/complex-illustrations/polar-form";
import { PowersOfOnePlusI } from "./components/complex-illustrations/powers-and-identities";
import { ConjugateSum } from "./components/complex-illustrations/powers-and-identities";
import { ComplexMultiply } from "./components/interactive/complex-multiply";
import { PowerSpiral } from "./components/interactive/power-spiral";
import { FoggyLadder } from "./components/sum-illustrations/induction-in-practice";
import { FactorTree } from "./components/sum-illustrations/induction-in-practice";
import { PaintedDoors } from "./components/sum-illustrations/induction-in-practice";
import { CrayonBoxes } from "./components/sum-illustrations/induction-in-practice";
import { OrangePyramid } from "./components/sum-illustrations/adding-up-powers";
import { StaircaseRectangle } from "./components/sum-illustrations/adding-up-powers";
import { CubesSquare } from "./components/sum-illustrations/adding-up-powers";
import { StampMaker } from "./components/interactive/stamp-maker";
import { SumPictures } from "./components/interactive/sum-pictures";
import { BouncingBall } from "./components/sum-illustrations/geometric-series";
import { ZenoWalk } from "./components/sum-illustrations/geometric-series";
import { DoseBuildUp } from "./components/sum-illustrations/geometric-series";
import { BookStack } from "./components/sum-illustrations/sums-that-never-settle";
import { HarmonicBlocks } from "./components/sum-illustrations/sums-that-never-settle";
import { GeometricBars } from "./components/interactive/geometric-bars";
import { PartialSums } from "./components/interactive/partial-sums";
import { PizzaSlices } from "./components/complex-illustrations/roots";
import { SquareRootsHalved } from "./components/complex-illustrations/roots";
import { RootPolygons } from "./components/complex-illustrations/roots";
import { CubeRootsEightI } from "./components/complex-illustrations/roots";
import { ParabolaAndRoots } from "./components/complex-illustrations/every-quadratic";
import { RootsOfUnity } from "./components/interactive/roots-of-unity";
import { ChocolateBoxes } from "./components/determinant-illustrations/order-three";
import { CubeToBox } from "./components/determinant-illustrations/order-three";
import { SarrusDiagonals } from "./components/determinant-illustrations/order-three";
import { ShelfPush } from "./components/determinant-illustrations/properties";
import { ShearedBox } from "./components/determinant-illustrations/properties";
import { Handedness } from "./components/determinant-illustrations/properties";
import { ColumnsInAPlane } from "./components/determinant-illustrations/properties";
import { Det3Expander } from "./components/interactive/det3-expander";
import { SquaresNeverNegative } from "./components/complex-illustrations/meeting-i";
import { MultiplyPreview } from "./components/complex-illustrations/meeting-i";
import { TimesITurns } from "./components/complex-illustrations/meeting-i";
import { PowersOfI } from "./components/complex-illustrations/meeting-i";
import { TreasureMap } from "./components/complex-illustrations/complex-plane";
import { PointsInPlane } from "./components/complex-illustrations/complex-plane";
import { SumParallelogram } from "./components/complex-illustrations/complex-plane";
import { DifferenceStep } from "./components/complex-illustrations/complex-plane";
import { ConjugateFlip } from "./components/complex-illustrations/complex-plane";
import { AbsoluteCircle } from "./components/complex-illustrations/complex-plane";
import { ComplexPlane } from "./components/interactive/complex-plane";
import { MatrixGrid } from "./components/interactive/matrix-grid";
import { ShoppingReceipts } from "./components/determinant-illustrations/matrices";
import { EntryAddress } from "./components/determinant-illustrations/matrices";
import { ColumnSteps } from "./components/determinant-illustrations/matrices";
import { PhotoPrints } from "./components/determinant-illustrations/order-two";
import { BoxAndSubtract } from "./components/determinant-illustrations/order-two";
import { TurnedParallelogram } from "./components/determinant-illustrations/order-two";
import { TwoOrientations } from "./components/determinant-illustrations/order-two";
import { ShearKeepsArea } from "./components/determinant-illustrations/order-two";

export const mathsMdxComponents = {
  AreaModel,
  DiagonalSquare,
  Graph,
  NumberLine,
  PlaneFigure,
  BoxDiagonal,
  CardTriangles,
  TornCorners,
  FenceWalk,
  PaperFold,
  CarpenterBoard,
  ClockHands,
  RailwayTrack,
  NumberLineWalk,
  InequalityScale,
  InequalityShift,
  ReciprocalSlider,
  TriangleInequality,
  SolutionScanner,
  GrowingSquare,
  RectangleFence,
  ClockArithmetic,
  RowsOfDots,
  DotGrid,
  TwoLines,
  SlopeExplorer,
  FractionBars,
  CompletingSquare,
  ParabolaCrossings,
  ParabolaVertex,
  SegmentDistances,
  AngleTurn,
  GreatCircles,
  GlobeTriangle,
  PythagorasSquares,
  BisectorDistances,
  ShortestDistance,
  Circumcircle,
  FrameBracing,
  TrussBridge,
  GlideFootprints,
  Kaleidoscope,
  TracingPaper,
  HingedDoor,
  PinnedSheet,
  ConveyorBelt,
  HalfTurnCard,
  RiverWalk,
  BilliardBank,
  MirrorLight,
  SocksAndShoes,
  MattressPositions,
  Snowflake,
  FanAndHubcap,
  DilationZoom,
  TranslationSlide,
  RotationTurn,
  MirrorLine,
  RiverRoute,
  RigidOrNot,
  OrderMatters,
  TwoMirrors,
  PutItBack,
  TriangleFromSides,
  SquareSymmetries,
  ThreeCubes,
  PillarLoad,
  CrushedIce,
  SquareCube,
  ZoomSquares,
  DiscZoom,
  PizzaCompare,
  GoatTether,
  InscribedPolygon,
  StretchDisc,
  WheelTrack,
  PizzaRearranged,
  SlantedPlate,
  LampShadow,
  WindingRoad,
  PaperSizes,
  GridTriangle,
  ZoomLengths,
  CoordinatePlotter,
  DistanceTriangle,
  CircleEquation,
  RationalPoints,
  GridReference,
  DroneAndTaxi,
  BuilderRope,
  ScalingSlider,
  LengthDirection,
  DroneSteps,
  StepAdder,
  RiverCrossing,
  HalfTurnPair,
  MoveExplorer,
  SpriteFrames,
  ShearKeepsArea,
  TwoOrientations,
  TurnedParallelogram,
  BoxAndSubtract,
  PhotoPrints,
  ColumnSteps,
  EntryAddress,
  ShoppingReceipts,
  MatrixGrid,
  ComplexPlane,
  AbsoluteCircle,
  ConjugateFlip,
  DifferenceStep,
  SumParallelogram,
  PointsInPlane,
  TreasureMap,
  PowersOfI,
  TimesITurns,
  MultiplyPreview,
  SquaresNeverNegative,
  Det3Expander,
  ColumnsInAPlane,
  Handedness,
  ShearedBox,
  ShelfPush,
  SarrusDiagonals,
  CubeToBox,
  ChocolateBoxes,
  RootsOfUnity,
  ParabolaAndRoots,
  CubeRootsEightI,
  RootPolygons,
  SquareRootsHalved,
  PizzaSlices,
  PartialSums,
  GeometricBars,
  HarmonicBlocks,
  BookStack,
  DoseBuildUp,
  ZenoWalk,
  BouncingBall,
  SumPictures,
  StampMaker,
  CubesSquare,
  StaircaseRectangle,
  OrangePyramid,
  CrayonBoxes,
  PaintedDoors,
  FactorTree,
  FoggyLadder,
  PowerSpiral,
  ComplexMultiply,
  ConjugateSum,
  PowersOfOnePlusI,
  TurnThenZoom,
  QuarterTurns,
  CramerSolver,
  FlatColumns,
  ReplacedColumn,
  BakeryReceipts,
  RectangleSqueeze,
  InsideTheCylinder,
  HalfBallStacks,
  ConeStacks,
  ParabolaStrips,
  LayerModels,
  UndoChain,
  CurveTracer,
  TicketArrows,
  PegChain,
  GiftWrap,
  PolarMapPicture,
  CliffBall,
  CuspCurve,
  SparklerTrail,
  CardShuffle,
  IterateMap,
  CountingTree,
  ComposeColumns,
  CardMoves,
  TurnPowers,
  DoublingJumps,
  PlaylistLoop,
  SlidingPuzzle,
  CycleViewer,
  LoopsJoin,
  LoopCut,
  GapColours,
  FourteenFifteen,
  SevenLoops,
  OutShuffleLoops,
  OutShuffle,
  HotelRooms,
  FivePoints,
  Pigeonholes,
  ArrowTests,
  TheatreSeats,
  SharedHook,
  SquaringPreimage,
  SquareStretch,
  MappingOrNot,
  CloakroomHooks,
  ArrowDiagram,
  ExponentialBase,
  LongDivision,
  BacteriaDoubling,
  ThreeBases,
  DoubleAndHalve,
  PowersOfTwoDots,
  PaperFolds,
  LineWithHole,
  RationalNearLine,
  SharingSweets,
  PolynomialRoots,
  FunctionMover,
  BoxVolume,
  CardBox,
  InverseMirror,
  EvenOddGraphs,
  StretchedRoot,
  SlidV,
  LakeReflection,
  RisingFalling,
  FloorStaircase,
  ReciprocalGraphs,
  AbsoluteValueGraph,
  SignSketch,
  CircleHalves,
  GraphShadows,
  WeatherForecast,
  InverseArrows,
  ArrowDiagrams,
  VendingMachine,
  VerticalLineTest,
  FunctionMachine,
  CompoundDial,
  LogChecker,
  CarbonHalving,
  TeaCooling,
  LogMirror,
  EveryHeight,
  RumourDoubling,
  TurnedParabola,
  TurnedHyperbola,
  TurnedEllipse,
  DegenerateCases,
  ShrinkingEllipse,
  ConicSorter,
  EllipseLines,
  EllipseFoci,
  SlidEllipse,
  EllipseParts,
  StretchedCircle,
  GardenerString,
  EllipseString,
  EccentricityDial,
  ConeSlices,
  BallPath,
  TangentOrVertical,
  SidewaysParabola,
  SameShape,
  SlidParabola,
  FountainJets,
  ParabolaTangent,
  ReflectionStep,
  EqualDistances,
  DishFocus,
  ParabolaFocus,
  TurnParabola,
  FlipParabola,
  StretchCircle,
  SlideRight,
  GraphMover,
  RadioStations,
  FocalDistances,
  AsymptoteGap,
  StandardHyperbola,
  MovedProduct,
  ProductBranches,
  PizzaShares,
  HyperbolaTurn,
  IdentityTree,
  IdentityChecker,
  RotateShape,
  TriangleLaws,
  TangentGraph,
  TangentLine,
  TrigZeros,
  WaveSlid,
  WaveWidened,
  WaveSqueezed,
  WaveTaller,
  WaveSymmetry,
  CosineShift,
  SineRepeats,
  CosineGraph,
  SineGraph,
  FerrisHeights,
  WaveTracer,
  HalfEquilateral,
  HalfSquare,
  MirrorIdentity,
  UnitCircle,
  TriangleRatios,
  RadianWrap,
  ChordTwoWays,
  PerpendicularFoot,
  LineCircle,
  SkewLines,
  CrossingPaths,
  SegmentSlider,
  LineThroughPoints,
  RayDirection,
  SpaceAxes,
  RoomDiagonal,
  GridCount,
};
