import com.comsol.model.*;
import com.comsol.model.util.*;

public class BuildOPGWModel {

    public static Model run() {
        try {
            Model model = ModelUtil.create("Model");
            model.label("OPGW_Multiphysics.mph");

            // 1. Global Parameters & Layer Conductance Sharing
            model.param().set("I_fault", "25[kA]", "RMS fault current");
            model.param().set("f0", "50[Hz]", "System frequency");
            model.param().set("T_amb", "293.15[K]", "Ambient temperature (20 degC)");
            model.param().set("sig_aa", "3.55e7[S/m]", "AA 1350-H19 conductivity");
            model.param().set("sig_acs", "1.15e7[S/m]", "ACS armor conductivity");
            model.param().set("sig_ss", "1.45e6[S/m]", "SS304 tube conductivity");
            model.param().set("A_aa", "pi*((7.5[mm])^2 - (5.0[mm])^2)", "AA layer area");
            model.param().set("A_acs", "pi*((5.0[mm])^2 - (2.5[mm])^2)", "ACS layer area");
            model.param().set("A_ss", "pi*((2.5[mm])^2 - (1.5[mm])^2)", "SS304 layer area");
            model.param().set("G_tot", "sig_aa*A_aa + sig_acs*A_acs + sig_ss*A_ss", "Total conductance");

            // 2. 2D Cross-Section Geometry (mm) + Center Point (0,0)
            model.component().create("comp1", true);
            model.component("comp1").geom().create("geom1", 2);
            model.component("comp1").geom("geom1").lengthUnit("mm");

            model.component("comp1").geom("geom1").create("pt1", "Point");
            model.component("comp1").geom("geom1").feature("pt1").set("p", new double[]{0.0, 0.0});

            double[] radii = {1.5, 2.5, 5.0, 7.5, 40.0};
            for (int i = 0; i < radii.length; i++) {
                String tag = "c" + (i + 1);
                model.component("comp1").geom("geom1").create(tag, "Circle");
                model.component("comp1").geom("geom1").feature(tag).set("r", radii[i]);
                model.component("comp1").geom("geom1").feature(tag).set("pos", new double[]{0.0, 0.0});
            }
            model.component("comp1").geom("geom1").run();

            // Domains: 1=Air, 2=AA1350, 3=ACS, 4=SS304 Tube, 5=Optical Core
            addLayerMaterial(model, "mat1", "Air", new int[]{1},
                "1[S/m]", "1", "1", "0.026[W/(m*K)]", "1.2[kg/m^3]", "1005[J/(kg*K)]", "1[Pa]", "0.3", "0");
            addLayerMaterial(model, "mat2", "Aluminum_1350", new int[]{2},
                "sig_aa", "1", "1", "230[W/(m*K)]", "2705[kg/m^3]", "900[J/(kg*K)]", "69[GPa]", "0.33", "23e-6[1/K]");
            addLayerMaterial(model, "mat3", "ACS_Armor", new int[]{3},
                "sig_acs", "1", "50", "85[W/(m*K)]", "6590[kg/m^3]", "530[J/(kg*K)]", "162[GPa]", "0.30", "13e-6[1/K]");
            addLayerMaterial(model, "mat4", "Stainless_Steel_304", new int[]{4},
                "sig_ss", "1", "1.02", "16.2[W/(m*K)]", "7900[kg/m^3]", "500[J/(kg*K)]", "193[GPa]", "0.29", "17.3e-6[1/K]");
            addLayerMaterial(model, "mat5", "Silica_Optical_Core", new int[]{5},
                "1e-12[S/m]", "1", "1", "1.38[W/(m*K)]", "2200[kg/m^3]", "740[J/(kg*K)]", "72[GPa]", "0.17", "0.55e-6[1/K]");

            // 3. Magnetic Fields (InductionCurrents) - Axial Fault Surge Excitation
            model.component("comp1").physics().create("mf", "InductionCurrents", "geom1");
            addCurrentLayer(model, "ecd1", 2, "(sig_aa/G_tot)*I_fault*sqrt(2)*sin(2*pi*f0*t)");
            addCurrentLayer(model, "ecd2", 3, "(sig_acs/G_tot)*I_fault*sqrt(2)*sin(2*pi*f0*t)");
            addCurrentLayer(model, "ecd3", 4, "(sig_ss/G_tot)*I_fault*sqrt(2)*sin(2*pi*f0*t)");

            // 4. Heat Transfer in Solids (ht) - Active on OPGW Domains [2, 3, 4, 5]
            model.component("comp1").physics().create("ht", "HeatTransfer", "geom1");
            model.component("comp1").physics("ht").selection().set(new int[]{2, 3, 4, 5});
            model.component("comp1").physics("ht").feature("init1").set("Tinit", "T_amb");
            model.component("comp1").physics("ht").create("hf1", "HeatFluxBoundary", 1);
            model.component("comp1").physics("ht").feature("hf1").selection().all();
            model.component("comp1").physics("ht").feature("hf1").set("HeatFluxType", "ConvectiveHeatFlux");
            model.component("comp1").physics("ht").feature("hf1").set("h", "15[W/(m^2*K)]");
            model.component("comp1").physics("ht").feature("hf1").set("Text", "T_amb");

            // 5. Solid Mechanics (solid) - Generalized Plane Strain on [2, 3, 4, 5]
            model.component("comp1").physics().create("solid", "SolidMechanics", "geom1");
            model.component("comp1").physics("solid").selection().set(new int[]{2, 3, 4, 5});
            model.component("comp1").physics("solid").prop("Type2D").set("Type2D", "GeneralizedPlaneStrain");
            model.component("comp1").physics("solid").create("fix1", "Fixed", 0);
            model.component("comp1").physics("solid").feature("fix1").selection().set(new int[]{1});

            // 6. Multiphysics Couplings (Electromagnetic Heating + Thermal Expansion)
            model.component("comp1").multiphysics().create("emh1", "ElectromagneticHeating", 2);
            model.component("comp1").multiphysics("emh1").selection().set(new int[]{2, 3, 4, 5});

            model.component("comp1").multiphysics().create("te1", "ThermalExpansion", 2);
            model.component("comp1").multiphysics("te1").selection().set(new int[]{2, 3, 4, 5});
            model.component("comp1").multiphysics("te1").set("Tref", "T_amb");

            // 7. Mesh & Parametric Time-Dependent Study (5, 15, 25 kA over 100 ms)
            model.component("comp1").mesh().create("mesh1");
            model.component("comp1").mesh("mesh1").autoMeshSize(4);
            model.component("comp1").mesh("mesh1").run();

            model.study().create("std1");
            model.study("std1").create("param", "Parametric");
            model.study("std1").feature("param").set("pname", new String[]{"I_fault"});
            model.study("std1").feature("param").set("plistarr", new String[]{"5[kA] 15[kA] 25[kA]"});

            model.study("std1").create("time", "Transient");
            model.study("std1").feature("time").set("tlist", "range(0, 0.002, 0.1)");
            model.study("std1").run();

            // 8. Evaluate & Export Peak Temperature and Axial Fiber Microstrain CSVs
            String[] dsets = model.result().dataset().tags();
            String solDset = dsets[dsets.length - 1];

            model.result().table().create("tbl1", "Table");
            model.result().numerical().create("max1", "MaxVolume");
            model.result().numerical("max1").selection().set(new int[]{2, 3, 4, 5});
            model.result().numerical("max1").set("data", solDset);
            model.result().numerical("max1").set("expr", new String[]{"T - 273.15"});
            model.result().numerical("max1").set("table", "tbl1");
            model.result().numerical("max1").setResult();

            model.result().export().create("exp1", "Table");
            model.result().export("exp1").set("table", "tbl1");
            model.result().export("exp1").set("filename", "opgw_temp.csv");
            model.result().export("exp1").run();

            model.result().table().create("tbl2", "Table");
            model.result().numerical().create("pev1", "EvalPoint");
            model.result().numerical("pev1").selection().geom("geom1", 0);
            model.result().numerical("pev1").selection().set(new int[]{1});
            model.result().numerical("pev1").set("data", solDset);
            model.result().numerical("pev1").set("expr", new String[]{"solid.eZ*1e6"});
            model.result().numerical("pev1").set("table", "tbl2");
            model.result().numerical("pev1").setResult();

            model.result().export().create("exp2", "Table");
            model.result().export("exp2").set("table", "tbl2");
            model.result().export("exp2").set("filename", "opgw_strain.csv");
            model.result().export("exp2").run();

            return model;
        } catch (Exception e) {
            e.printStackTrace();
            throw new RuntimeException(e);
        }
    }

    private static void addCurrentLayer(Model model, String tag, int domain, String jzExpr) {
        model.component("comp1").physics("mf").create(tag, "ExternalCurrentDensity", 2);
        model.component("comp1").physics("mf").feature(tag).selection().set(new int[]{domain});
        model.component("comp1").physics("mf").feature(tag).set("Je", new String[]{"0", "0", jzExpr});
    }

    private static void addLayerMaterial(
            Model model, String tag, String label, int[] domains,
            String sigma, String epsr, String mur, String k, String rho,
            String cp, String E, String nu, String alpha) {
        model.component("comp1").material().create(tag, "Common");
        model.component("comp1").material(tag).label(label);
        model.component("comp1").material(tag).selection().set(domains);
        model.component("comp1").material(tag).propertyGroup("def").set("electricconductivity", sigma);
        model.component("comp1").material(tag).propertyGroup("def").set("relpermittivity", epsr);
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

    public static void main(String[] args) {
        run();
    }
}
