import com.comsol.model.*;
import com.comsol.model.util.*;
import java.util.Arrays;

/**
 * 6-Layer Coupled Electro-Thermo-Mechanical (ETM) OPGW Model in COMSOL 6.4
 * Aligned with:
 *   - Jurado-Perez et al. (2026), MDPI Eng 7, 372 (6-layer OD 20 mm, T-dep properties, Lorentz JxB)
 *   - Ashfaq et al. (2025), Nature Sci. Rep. 15:21949 (Outer-Al / Inner-Steel hybrid Cable C, IEC 60949)
 *   - Adapted to Nepal 230 kV grid frequency (f0 = 50 Hz), fault levels 5, 15, 25 kA RMS, 0-500 ms.
 */
public class BuildOPGWModel {

    private static void makeBall(Model model, String tag, int dim, String px, String py, String rad) {
        model.component("comp1").selection().create(tag, "Ball");
        model.component("comp1").selection(tag).set("entitydim", dim);
        model.component("comp1").selection(tag).set("posx", px);
        model.component("comp1").selection(tag).set("posy", py);
        model.component("comp1").selection(tag).set("r", rad);
        model.component("comp1").selection(tag).set("condition", "intersects");
    }

    private static void addMaterial(
            Model model, String tag, String selName,
            String sigma, String mur, String k, String rho, String cp,
            String E, String nu, String alpha) {
        model.component("comp1").material().create(tag, "Common");
        model.component("comp1").material(tag).selection().named(selName);
        model.component("comp1").material(tag).propertyGroup("def").set("electricconductivity", sigma);
        model.component("comp1").material(tag).propertyGroup("def").set("relpermittivity", "1");
        model.component("comp1").material(tag).propertyGroup("def").set("relpermeability", mur);
        model.component("comp1").material(tag).propertyGroup("def").set("thermalconductivity", k);
        model.component("comp1").material(tag).propertyGroup("def").set("density", rho);
        model.component("comp1").material(tag).propertyGroup("def").set("heatcapacity", cp);
        model.component("comp1").material(tag).propertyGroup().create("Enu", "Young's modulus and Poisson's ratio");
        model.component("comp1").material(tag).propertyGroup("Enu").set("youngsmodulus", E);
        model.component("comp1").material(tag).propertyGroup("Enu").set("poissonsratio", nu);
        model.component("comp1").material(tag).propertyGroup().create("ThermalExpansion", "Thermal expansion");
        model.component("comp1").material(tag).propertyGroup("ThermalExpansion").set("thermalexpansioncoefficient", alpha);
    }

    public static Model run() {
        Model model = ModelUtil.create("Model");
        model.label("OPGW_Multiphysics_ETM.mph");

        // 1. Global Parameters
        model.param().set("I_fault", "25[kA]", "RMS Short-Circuit Fault Current");
        model.param().set("f0", "50[Hz]", "Nepal 230 kV Grid Frequency");
        model.param().set("T_amb", "293.15[K]", "Ambient Temperature (20 degC)");
        model.param().set("h_conv", "15[W/(m^2*K)]", "Natural Convection Coefficient");

        // 2. 2D Cross-Section Geometry (6 concentric OPGW layers + Air, OD = 20 mm)
        model.component().create("comp1", true);
        model.component("comp1").geom().create("geom1", 2);
        model.component("comp1").geom("geom1").lengthUnit("mm");

        double[] radii = {0.5, 0.8, 1.2, 4.5, 7.5, 10.0, 40.0};
        for (int i = 0; i < radii.length; i++) {
            String tag = "c" + (i + 1);
            model.component("comp1").geom("geom1").create(tag, "Circle");
            model.component("comp1").geom("geom1").feature(tag).set("r", radii[i]);
        }
        model.component("comp1").geom("geom1").create("pt1", "Point");
        model.component("comp1").geom("geom1").feature("pt1").set("p", new double[]{0.0, 0.0});
        model.component("comp1").geom("geom1").run();

        // 3. Coordinate-Based Named Selections
        makeBall(model, "sel_fiber",  2, "0.25[mm]", "0[mm]", "0.05[mm]");
        makeBall(model, "sel_coat",   2, "0.65[mm]", "0[mm]", "0.05[mm]");
        makeBall(model, "sel_gel",    2, "1.00[mm]", "0[mm]", "0.05[mm]");
        makeBall(model, "sel_steel",  2, "2.85[mm]", "0[mm]", "0.10[mm]");
        makeBall(model, "sel_acs",    2, "6.00[mm]", "0[mm]", "0.10[mm]");
        makeBall(model, "sel_al",     2, "8.75[mm]", "0[mm]", "0.10[mm]");
        makeBall(model, "sel_air",    2, "25.0[mm]", "0[mm]", "0.50[mm]");
        makeBall(model, "sel_center", 0, "0[mm]",    "0[mm]", "0.05[mm]");

        model.component("comp1").selection().create("sel_metal", "Union");
        model.component("comp1").selection("sel_metal")
             .set("input", new String[]{"sel_steel", "sel_acs", "sel_al"});

        model.component("comp1").selection().create("sel_opgw", "Union");
        model.component("comp1").selection("sel_opgw")
             .set("input", new String[]{"sel_fiber", "sel_coat", "sel_gel", "sel_steel", "sel_acs", "sel_al"});

        model.component("comp1").selection().create("sel_opgw_ext", "Adjacent");
        model.component("comp1").selection("sel_opgw_ext").set("input", new String[]{"sel_opgw"});

        System.out.println("Domain map -> fiber:" + Arrays.toString(model.component("comp1").selection("sel_fiber").entities(2))
            + " coat:"  + Arrays.toString(model.component("comp1").selection("sel_coat").entities(2))
            + " gel:"   + Arrays.toString(model.component("comp1").selection("sel_gel").entities(2))
            + " steel:" + Arrays.toString(model.component("comp1").selection("sel_steel").entities(2))
            + " acs:"   + Arrays.toString(model.component("comp1").selection("sel_acs").entities(2))
            + " al:"    + Arrays.toString(model.component("comp1").selection("sel_al").entities(2))
            + " air:"   + Arrays.toString(model.component("comp1").selection("sel_air").entities(2))
            + " extBnd:"+ Arrays.toString(model.component("comp1").selection("sel_opgw_ext").entities(1)));

        // Temperature rise above ambient (unitless degC)
        model.component("comp1").variable().create("var1");
        model.component("comp1").variable("var1").set("dT_C", "max(0, (T - 293.15[K])/1[K])");

        // 4. Materials (IEEE 738 / Jurado-Perez et al. 2026 Table 1)
        model.component("comp1").material().create("mat_air", "Common");
        model.component("comp1").material("mat_air").selection().named("sel_air");
        model.component("comp1").material("mat_air").propertyGroup("def").set("electricconductivity", "1[S/m]");
        model.component("comp1").material("mat_air").propertyGroup("def").set("relpermittivity", "1");
        model.component("comp1").material("mat_air").propertyGroup("def").set("relpermeability", "1");

        // Layer 6: AA 1350-H19 Aluminum (T-dependent sigma, k, cp)
        addMaterial(model, "mat_al", "sel_al",
            "3.53e7[S/m]/(1 + 4.03e-3*dT_C)", "1",
            "237[W/(m*K)]/(1 + 2.5e-4*dT_C)", "2705[kg/m^3]",
            "900[J/(kg*K)]*(1 + 4.5e-4*dT_C)",
            "69e9[Pa]", "0.33", "23e-6[1/K]");

        // Layer 5: ACS Wires (Aluminum-Clad Steel, mu_r = 150)
        addMaterial(model, "mat_acs", "sel_acs",
            "6.67e6[S/m]/(1 + 3.8e-3*dT_C)", "150",
            "30[W/(m*K)]", "6590[kg/m^3]", "520[J/(kg*K)]",
            "162e9[Pa]", "0.30", "23e-6[1/K]");

        // Layer 4: AISI 304 Stainless Steel Tube
        addMaterial(model, "mat_steel", "sel_steel",
            "1.39e6[S/m]/(1 + 1.0e-3*dT_C)", "1.02",
            "16.2[W/(m*K)]", "7900[kg/m^3]", "500[J/(kg*K)]",
            "193e9[Pa]", "0.29", "17e-6[1/K]");

        // Layer 3: Thixotropic Filling Gel
        addMaterial(model, "mat_gel", "sel_gel",
            "1e-10[S/m]", "1",
            "0.18[W/(m*K)]", "950[kg/m^3]", "2000[J/(kg*K)]",
            "0.05e9[Pa]", "0.45", "100e-6[1/K]");

        // Layer 2: Acrylate/PBT Polymer Coating
        addMaterial(model, "mat_coat", "sel_coat",
            "1e-12[S/m]", "1",
            "0.20[W/(m*K)]", "1190[kg/m^3]", "1500[J/(kg*K)]",
            "3.0e9[Pa]", "0.38", "80e-6[1/K]");

        // Layer 1: Optical Fiber Core (Silica SiO2)
        addMaterial(model, "mat_fiber", "sel_fiber",
            "1e-10[S/m]", "1",
            "1.4[W/(m*K)]", "2200[kg/m^3]", "740[J/(kg*K)]",
            "72e9[Pa]", "0.17", "0.55e-6[1/K]");

        // 5. Physics 1: Magnetic Fields (Non-uniform AC current & skin effect)
        model.component("comp1").physics().create("mf", "InductionCurrents", "geom1");
        model.component("comp1").physics("mf").create("coil1", "Coil", 2);
        model.component("comp1").physics("mf").feature("coil1").selection().named("sel_metal");
        model.component("comp1").physics("mf").feature("coil1").set("ConductorModel", "Single");
        model.component("comp1").physics("mf").feature("coil1").set("CoilExcitation", "Current");
        model.component("comp1").physics("mf").feature("coil1").set("ICoil", "I_fault*sqrt(2)*sin(2*pi*f0*t)");

        // 6. Physics 2: Heat Transfer in Solids (Non-adiabatic convection)
        model.component("comp1").physics().create("ht", "HeatTransfer", "geom1");
        model.component("comp1").physics("ht").selection().named("sel_opgw");
        model.component("comp1").physics("ht").feature("init1").set("Tinit", "T_amb");
        model.component("comp1").physics("ht").create("hf1", "HeatFluxBoundary", 1);
        model.component("comp1").physics("ht").feature("hf1").selection().named("sel_opgw_ext");
        model.component("comp1").physics("ht").feature("hf1").set("HeatFluxType", "ConvectiveHeatFlux");
        model.component("comp1").physics("ht").feature("hf1").set("h", "h_conv");
        model.component("comp1").physics("ht").feature("hf1").set("Text", "T_amb");

        // 7. Physics 3: Solid Mechanics (Generalized Plane Strain + Lorentz Pinch Force)
        model.component("comp1").physics().create("solid", "SolidMechanics", "geom1");
        model.component("comp1").physics("solid").selection().named("sel_opgw");
        model.component("comp1").physics("solid").prop("Type2D").set("Type2D", "GeneralizedPlaneStrain");
        model.component("comp1").physics("solid").create("fix1", "Fixed", 0);
        model.component("comp1").physics("solid").feature("fix1").selection().named("sel_center");
        model.component("comp1").physics("solid").create("bl1", "BodyLoad", 2);
        model.component("comp1").physics("solid").feature("bl1").selection().named("sel_metal");
        model.component("comp1").physics("solid").feature("bl1")
             .set("FperVol", new String[]{"-mf.Jz*mf.By", "mf.Jz*mf.Bx", "0"});

        // 8. Multiphysics Couplings (EM Heating + Thermal Expansion)
        model.component("comp1").multiphysics().create("emh1", "ElectromagneticHeating", 2);
        model.component("comp1").multiphysics("emh1").selection().named("sel_opgw");
        model.component("comp1").multiphysics().create("te1", "ThermalExpansion", 2);
        model.component("comp1").multiphysics("te1").selection().named("sel_opgw");
        model.component("comp1").multiphysics("te1").set("Tref", "T_amb");

        // 9. Mesh
        model.component("comp1").mesh().create("mesh1");
        model.component("comp1").mesh("mesh1").autoMeshSize(5);
        model.component("comp1").mesh("mesh1").run();

        // 10. Study: Parametric Sweep (5, 15, 25 kA) over 0-500 ms
        model.study().create("std1");
        model.study("std1").create("param", "Parametric");
        model.study("std1").feature("param").set("pname", new String[]{"I_fault"});
        model.study("std1").feature("param").set("plistarr", new String[]{"5[kA] 15[kA] 25[kA]"});
        model.study("std1").create("time", "Transient");
        model.study("std1").feature("time").set("tlist", "range(0, 0.01, 0.5)");

        System.out.println("Solving 6-layer coupled ETM OPGW model (5, 15, 25 kA; 0-500 ms)...");
        model.study("std1").run();

        try {
            model.save("OPGW_Multiphysics_ETM.mph");

            String[] dsets = model.result().dataset().tags();
            String solDset = dsets[dsets.length - 1];
            System.out.println("Exporting results from dataset: " + solDset);

            // (a) Outer Aluminum Layer Peak Temperature (degC)
            model.result().table().create("tbl_tal", "Table");
            model.result().numerical().create("max_tal", "MaxSurface");
            model.result().numerical("max_tal").selection().named("sel_al");
            model.result().numerical("max_tal").set("data", solDset);
            model.result().numerical("max_tal").set("expr", new String[]{"T - 273.15"});
            model.result().numerical("max_tal").set("table", "tbl_tal");
            model.result().numerical("max_tal").setResult();
            model.result().export().create("exp_tal", "Table");
            model.result().export("exp_tal").set("table", "tbl_tal");
            model.result().export("exp_tal").set("filename", "opgw_temp_outer.csv");
            model.result().export("exp_tal").run();

            // (b) Optical Fiber Core Temperature at (0,0) (degC)
            model.result().table().create("tbl_tcore", "Table");
            model.result().numerical().create("pev_tcore", "EvalPoint");
            model.result().numerical("pev_tcore").selection().named("sel_center");
            model.result().numerical("pev_tcore").set("data", solDset);
            model.result().numerical("pev_tcore").set("expr", new String[]{"T - 273.15"});
            model.result().numerical("pev_tcore").set("table", "tbl_tcore");
            model.result().numerical("pev_tcore").setResult();
            model.result().export().create("exp_tcore", "Table");
            model.result().export("exp_tcore").set("table", "tbl_tcore");
            model.result().export("exp_tcore").set("filename", "opgw_temp_core.csv");
            model.result().export("exp_tcore").run();

            // (c) Axial Optical-Fiber Microstrain at (0,0) (ue)
            model.result().table().create("tbl_strain", "Table");
            model.result().numerical().create("pev_strain", "EvalPoint");
            model.result().numerical("pev_strain").selection().named("sel_center");
            model.result().numerical("pev_strain").set("data", solDset);
            model.result().numerical("pev_strain").set("expr", new String[]{"solid.eZ*1e6"});
            model.result().numerical("pev_strain").set("table", "tbl_strain");
            model.result().numerical("pev_strain").setResult();
            model.result().export().create("exp_strain", "Table");
            model.result().export("exp_strain").set("table", "tbl_strain");
            model.result().export("exp_strain").set("filename", "opgw_strain.csv");
            model.result().export("exp_strain").run();

            // (d) Peak von Mises Equivalent Stress in Metallic Layers (MPa)
            model.result().table().create("tbl_vm", "Table");
            model.result().numerical().create("max_vm", "MaxSurface");
            model.result().numerical("max_vm").selection().named("sel_metal");
            model.result().numerical("max_vm").set("data", solDset);
            model.result().numerical("max_vm").set("expr", new String[]{"solid.mises/1e6"});
            model.result().numerical("max_vm").set("table", "tbl_vm");
            model.result().numerical("max_vm").setResult();
            model.result().export().create("exp_vm", "Table");
            model.result().export("exp_vm").set("table", "tbl_vm");
            model.result().export("exp_vm").set("filename", "opgw_stress_vm.csv");
            model.result().export("exp_vm").run();

            System.out.println("ALL 4 COMSOL ETM CSV EXPORTS COMPLETE!");
        } catch (Exception e) {
            e.printStackTrace();
            throw new RuntimeException(e);
        }
        return model;
    }

    public static void main(String[] args) { run(); }
}
