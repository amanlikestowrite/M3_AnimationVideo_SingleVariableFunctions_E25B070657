"""
generate_ggb.py — Generate an interactive GeoGebra (.ggb) file for
f(x) = x^2 - 4x + 3 = (x - 1)(x - 3) = (x - 2)^2 - 1.

A .ggb file is a standard ZIP archive containing `geogebra.xml`.
Includes:
- Function f(x) = x^2 - 4x + 3
- Roots R1=(1, 0), R2=(3, 0)
- y-intercept Y0=(0, 3) and symmetric mirror M=(4, 3)
- Vertex V=(2, -1) and axis of symmetry x = 2
- Interactive input slider x_0 in [-1, 5] with dynamic point P=(x_0, f(x_0))
  and vertical line x = x_0 (Vertical Line Test)
"""

import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from config import REPO_DIR, STUDENT_ID

GEOGEBRA_XML = """<?xml version="1.0" encoding="utf-8"?>
<geogebra format="5.0" version="5.0.0.0" app="classic" platform="w" xsi:noNamespaceSchemaLocation="http://www.geogebra.org/apps/xsd/ggb.xsd" xmlns="" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" >
<gui>
	<window width="1280" height="720" />
	<perspectives>
		<perspective id="tmp">
			<panes>
				<pane location="" divider="0.25" orientation="1" />
			</panes>
			<views>
				<view id="2" visible="true" inframe="false" stylebar="true" location="3" size="320" window="100,100,600,400" />
				<view id="1" visible="true" inframe="false" stylebar="true" location="1" size="960" window="100,100,600,400" />
			</views>
			<toolbar show="true" items="0 73 62 | 1 501 67 , 5 19 , 72 75 76 | 2 15 45 , 18 65 , 7 37 | 4 3 8 9 , 13 44 , 58 , 47 | 16 51 64 , 70 | 10 34 53 11 , 24  20 22 , 21 23 | 55 56 57 , 12 | 36 46 , 38 49  50 , 71  14  68 | 30 29 54 32 31 33 | 25 17 26 60 52 61 | 40 41 42 , 27 28 35 , 6" position="1" help="false" />
			<input show="true" cmd="true" top="algebra" />
		</perspective>
	</perspectives>
</gui>
<euclidianView>
	<viewNumber viewNo="1"/>
	<size width="960" height="640"/>
	<coordSystem xZero="360.0" yZero="480.0" scale="65.0" yscale="48.0"/>
	<evSettings axes="true" grid="true" gridIsBold="false" pointCapturing="3" rightAngleStyle="1" checkboxSize="26" gridType="0"/>
	<bgColor r="255" g="255" b="255"/>
	<axesColor r="51" g="65" b="85"/>
	<gridColor r="203" g="213" b="225"/>
	<lineStyle axes="1" grid="0"/>
	<axis id="0" show="true" label="x" unitLabel="" tickStyle="1" showNumbers="true"/>
	<axis id="1" show="true" label="f(x)" unitLabel="" tickStyle="1" showNumbers="true"/>
</euclidianView>
<kernel>
	<continuous val="false"/>
	<usePathAndRegionParameters val="true"/>
	<decimals val="2"/>
	<angleUnit val="degree"/>
	<algebraStyle val="0" spreadsheet="0"/>
	<coordStyle val="0"/>
</kernel>
<construction title="Single-Variable Functions &amp; Graphs (E25B070657)" author="Aman Sharma" date="2026-11-25">
	<expression label="f" exp="f(x) = x^2 - 4*x + 3"/>
	<element type="function" label="f">
		<show object="true" label="true"/>
		<objColor r="29" g="78" b="216" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="0"/>
		<lineStyle thickness="5" type="0" typeHidden="1"/>
	</element>
	<expression label="x_{0}" exp="3"/>
	<element type="numeric" label="x_{0}">
		<value val="3"/>
		<show object="true" label="true"/>
		<objColor r="37" g="99" b="235" alpha="0.1"/>
		<layer val="0"/>
		<labelMode val="1"/>
		<slider min="-1" max="5" absoluteScreenLocation="true" width="220" x="40" y="60" fixed="false" horizontal="true" showAlgebra="true"/>
		<lineStyle thickness="10" type="0" typeHidden="1"/>
		<animation step="0.1" speed="1" type="0" playing="false"/>
	</element>
	<expression label="R_{1}" exp="(1, 0)" type="point"/>
	<element type="point" label="R_{1}">
		<show object="true" label="true"/>
		<objColor r="22" g="163" b="74" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="Root (1, 0)"/>
		<pointSize val="5"/>
		<pointStyle val="0"/>
	</element>
	<expression label="R_{2}" exp="(3, 0)" type="point"/>
	<element type="point" label="R_{2}">
		<show object="true" label="true"/>
		<objColor r="22" g="163" b="74" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="Root (3, 0)"/>
		<pointSize val="5"/>
		<pointStyle val="0"/>
	</element>
	<expression label="Y_{0}" exp="(0, 3)" type="point"/>
	<element type="point" label="Y_{0}">
		<show object="true" label="true"/>
		<objColor r="234" g="88" b="12" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="y-int (0, 3)"/>
		<pointSize val="5"/>
		<pointStyle val="0"/>
	</element>
	<expression label="M" exp="(4, 3)" type="point"/>
	<element type="point" label="M">
		<show object="true" label="true"/>
		<objColor r="234" g="88" b="12" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="Mirror (4, 3)"/>
		<pointSize val="5"/>
		<pointStyle val="0"/>
	</element>
	<expression label="V" exp="(2, -1)" type="point"/>
	<element type="point" label="V">
		<show object="true" label="true"/>
		<objColor r="22" g="163" b="74" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="Vertex (2, -1)"/>
		<pointSize val="6"/>
		<pointStyle val="0"/>
	</element>
	<expression label="sym" exp="x = 2" type="line"/>
	<element type="line" label="sym">
		<show object="true" label="true"/>
		<objColor r="124" g="58" b="237" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="Axis of symmetry x = 2"/>
		<lineStyle thickness="3" type="15" typeHidden="1"/>
	</element>
	<expression label="vlt" exp="x = x_{0}" type="line"/>
	<element type="line" label="vlt">
		<show object="true" label="true"/>
		<objColor r="14" g="165" b="233" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="3"/>
		<caption val="Vertical Line Test"/>
		<lineStyle thickness="2" type="10" typeHidden="1"/>
	</element>
	<expression label="P" exp="(x_{0}, f(x_{0}))" type="point"/>
	<element type="point" label="P">
		<show object="true" label="true"/>
		<objColor r="220" g="38" b="38" alpha="0.0"/>
		<layer val="0"/>
		<labelMode val="2"/>
		<pointSize val="6"/>
		<pointStyle val="0"/>
	</element>
</construction>
</geogebra>
"""


def main() -> None:
    # Validate XML well-formedness first
    ET.fromstring(GEOGEBRA_XML)

    out_ggb = REPO_DIR / f"SingleVariableFunctions_{STUDENT_ID}.ggb"
    with zipfile.ZipFile(out_ggb, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("geogebra.xml", GEOGEBRA_XML.encode("utf-8"))

    # Verify archive integrity
    with zipfile.ZipFile(out_ggb, "r") as zf:
        names = zf.namelist()
        assert "geogebra.xml" in names
        ET.fromstring(zf.read("geogebra.xml"))

    print(f"Generated valid GeoGebra archive: {out_ggb} ({out_ggb.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
