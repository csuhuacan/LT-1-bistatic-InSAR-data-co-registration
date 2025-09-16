import matplotlib.pyplot as plt
import numpy as np
from math import *
from j_ph_slope_base import *

"""
# Class ReadDemPar
# 功能:用于读取并存储DEM头文件,文件格式见说明书
# author:csuhuacan@163.com,2022.1.14
"""
class ReadDemPar:
    def __init__(self, DEM_par):
        with open(DEM_par) as f:
            for line in f:
                if 'title' in line:
                    s = line.split()
                    self.title = s[1]

                if 'DEM_projection' in line:
                    s = line.split()
                    self.DEM_projection = s[1]

                if 'data_format' in line:
                    s = line.split()
                    self.data_format = s[1]

                if 'DEM_hgt_offset' in line:
                    s = line.split()
                    self.DEM_hgt_offset = float(s[1])

                if 'DEM_scale' in line:
                    s = line.split()
                    self.DEM_scale = float(s[1])

                if 'width' in line:
                    s = line.split()
                    self.width = int(s[1])

                if 'nlines' in line:
                    s = line.split()
                    self.nlines = int(s[1])

                if 'corner_lat' in line:
                    s = line.split()
                    self.corner_lat = float(s[1])

                if 'corner_lon' in line:
                    s = line.split()
                    self.corner_lon = float(s[1])

                if 'post_lat' in line:
                    s = line.split()
                    self.post_lat = float(s[1])

                if 'post_lon' in line:
                    s = line.split()
                    self.post_lon = float(s[1])

                if 'ellipsoid_name' in line:
                    s = line.split()
                    self.ellipsoid_name = s[1]

                if 'ellipsoid_ra' in line:
                    s = line.split()
                    self.ellipsoid_ra = float(s[1])

                if 'ellipsoid_reciprocal_flattening' in line:
                    s = line.split()
                    self.ellipsoid_reciprocal_flattening = float(s[1])


"""
# class ReadSlcPar
# 功能:用于读取并存储slc SAR数据的头文件,文件格式见说明书
# author:csuhuacan@163.com,2022.1.14
"""
class ReadSlcPar:
    def __init__(self, SLC_par):
        with open(SLC_par) as f:
            i = 0
            for line in f:
                if 'title' in line:
                    s = line.split()
                    self.title = s[1]

                if 'sensor' in line:
                    s = line.split()
                    self.sensor = s[1]

                if 'date' in line:
                    s = line.split()
                    self.date = s[1:5]

                if 'start_time' in line:
                    s = line.split()
                    self.start_time = float(s[1])

                if 'center_time' in line:
                    s = line.split()
                    self.center_time = float(s[1])

                if 'end_time' in line:
                    s = line.split()
                    self.end_time = float(s[1])

                if 'azimuth_line_time' in line:
                    s = line.split()
                    self.azimuth_line_time = float(s[1])

                if 'line_header_size' in line:
                    s = line.split()
                    self.line_header_size = int(s[1])

                if 'range_samples' in line:
                    s = line.split()
                    self.range_samples = int(s[1])

                if 'azimuth_lines' in line:
                    s = line.split()
                    self.azimuth_lines = int(s[1])

                if 'range_looks' in line:
                    s = line.split()
                    self.range_looks = int(s[1])

                if 'azimuth_looks' in line:
                    s = line.split()
                    self.azimuth_looks = int(s[1])

                if 'image_format' in line:
                    s = line.split()
                    self.image_format = s[1]

                if 'image_geometry' in line:
                    s = line.split()
                    self.image_geometry = s[1]

                if 'range_scale_factor' in line:
                    s = line.split()
                    self.range_scale_factor = float(s[1])

                if 'azimuth_scale_factor' in line:
                    s = line.split()
                    self.azimuth_scale_factor = float(s[1])

                if 'center_latitude' in line:
                    s = line.split()
                    self.center_latitude = float(s[1])

                if 'center_longitude' in line:
                    s = line.split()
                    self.center_longitude = float(s[1])

                if 'heading' in line:
                    s = line.split()
                    self.heading = float(s[1])

                if 'range_pixel_spacing' in line:
                    s = line.split()
                    self.range_pixel_spacing = float(s[1])

                if 'azimuth_pixel_spacing' in line:
                    s = line.split()
                    self.azimuth_pixel_spacing = float(s[1])

                if 'near_range_slc' in line:
                    s = line.split()
                    self.near_range_slc = float(s[1])

                if 'center_range_slc' in line:
                    s = line.split()
                    self.center_range_slc = float(s[1])
                    
                if 'azimuth_angle' in line:
                   s = line.split()
                   self.az_ang = float(s[1])

                if 'far_range_slc' in line:
                    s = line.split()
                    self.far_range_slc = float(s[1])

                if 'first_slant_range_polynomial' in line:
                    s = line.split()
                    dpo = np.zeros((6), dtype='float64')
                    dpo[0] = float(s[1])
                    dpo[1] = float(s[2])
                    dpo[2] = float(s[3])
                    dpo[3] = float(s[4])
                    dpo[4] = float(s[5])
                    dpo[5] = float(s[6])
                    self.fsrp = dpo

                if 'center_slant_range_polynomial' in line:
                    s = line.split()
                    dpo = np.zeros((6), dtype='float64')
                    dpo[0] = float(s[1])
                    dpo[1] = float(s[2])
                    dpo[2] = float(s[3])
                    dpo[3] = float(s[4])
                    dpo[4] = float(s[5])
                    dpo[5] = float(s[6])
                    self.csrp = dpo

                if 'last_slant_range_polynomial' in line:
                    s = line.split()
                    dpo = np.zeros((6), dtype='float64')
                    dpo[0] = float(s[1])
                    dpo[1] = float(s[2])
                    dpo[2] = float(s[3])
                    dpo[3] = float(s[4])
                    dpo[4] = float(s[5])
                    dpo[5] = float(s[6])
                    self.lsrp = dpo

                if 'incidence_angle' in line:
                    s = line.split()
                    self.incidence_angle = float(s[1])

                if 'azimuth_deskew' in line:
                    s = line.split()
                    self.azimuth_deskew = s[1]

                if 'azimuth_angle' in line:
                    s = line.split()
                    self.azimuth_angle = float(s[1])

                if 'radar_frequency' in line:
                    s = line.split()
                    self.radar_frequency = float(s[1])

                if 'adc_sampling_rate' in line:
                    s = line.split()
                    self.adc_sampling_rate = float(s[1])

                if 'chirp_bandwidth' in line:
                    s = line.split()
                    self.chirp_bandwidth = float(s[1])

                if 'prf' in line:
                    s = line.split()
                    self.prf = float(s[1])

                if 'azimuth_proc_bandwidth' in line:
                    s = line.split()
                    self.azimuth_proc_bandwidth = float(s[1])

                if 'doppler_polynomial' in line:
                    s = line.split()
                    dpo = np.zeros((4), dtype='float64')
                    dpo[0] = float(s[1])
                    dpo[1] = float(s[2])
                    dpo[2] = float(s[3])
                    dpo[3] = float(s[4])
                    self.dp = dpo

                if 'doppler_poly_dot' in line:
                    s = line.split()
                    dpo = np.zeros((4), dtype='float64')
                    dpo[0] = float(s[1])
                    dpo[1] = float(s[2])
                    dpo[2] = float(s[3])
                    dpo[3] = float(s[4])
                    self.dpd = dpo

                if 'doppler_poly_ddot' in line:
                    s = line.split()
                    dpo = np.zeros((4), dtype='float64')
                    dpo[0] = float(s[1])
                    dpo[1] = float(s[2])
                    dpo[2] = float(s[3])
                    dpo[3] = float(s[4])
                    self.dpdd = dpo

                if 'receiver_gain' in line:
                    s = line.split()
                    self.receiver_gain = float(s[1])

                if 'calibration_gain' in line:
                    s = line.split()
                    self.calibration_gain = float(s[1])

                if 'sar_to_earth_center' in line:
                    s = line.split()
                    self.sar_to_earth_center = float(s[1])

                if 'earth_radius_below_sensor' in line:
                    s = line.split()
                    self.earth_radius_below_sensor = float(s[1])

                if 'earth_semi_major_axis' in line:
                    s = line.split()
                    self.earth_semi_major_axis = float(s[1])

                if 'earth_semi_minor_axis' in line:
                    s = line.split()
                    self.earth_semi_minor_axis = float(s[1])

                if 'number_of_state_vectors' in line:
                    s = line.split()
                    self.number_of_state_vectors = int(s[1])
                    # 创建轨道数组和速度数组
                    position = np.zeros((int(s[1]), 3), dtype='float64')
                    velocity = np.zeros((int(s[1]), 3), dtype='float64')

                if 'time_of_first_state_vector' in line:
                    s = line.split()
                    self.time_of_first_state_vector = float(s[1])

                if 'state_vector_interval' in line:
                    s = line.split()
                    self.state_vector_interval = float(s[1])

                # 读取轨道数据
                if 'state_vector_position' in line:
                    s = line.split()
                    position[i, 0] = s[1]
                    position[i, 1] = s[2]
                    position[i, 2] = s[3]

                if 'state_vector_velocity' in line:
                    s = line.split()
                    velocity[i, 0] = s[1]
                    velocity[i, 1] = s[2]
                    velocity[i, 2] = s[3]
                    i = i + 1
        self.position = position
        self.velocity = velocity


def read_file_as_str(file_path):
    """
    Function:
      读取txt中的字符串,返回为列表
    Author:
      csuhuacan@163.com,2023.4.3
    Parameters:
      file_path:输入文件的路径
      
    Returns: 
      1:字符串列表
    Raises:
      KeyError - raises an exception 
    """

    goal = np.empty((0,1))
    if not os.path.isfile(file_path):
        raise TypeError(file_path + " does not exist")

    f = open(file_path, "r",encoding='utf-8')
    
    for line in f:
        end = len(line)
        goal=np.vstack((goal, line[0:end-1]))

    return goal

def Check_geocode(geo_qu):
    """
    Function:
      根据拟合的结果选择是否需要重新进行地理编码的精化
    Author:
      csuhuacan@163.com,2023.11.17
    Parameters:
      geo_qu:地理编码拟合质量文件
    Returns: 
      flag:0(无需精化),1(地理编码例如在平地区域拟合质量不好,扩大匹配窗口),2(没有选到控制点)
    Raises:
      KeyError - raises an exception 
    """
    soluton = 0
    samples = 0
    rg = 0
    az = 0
    flag = 0
    with open(geo_qu) as f:
            for line in f:
                if 'final solution:' in line and 'offset estimates accepted out of' in line:
                    s = line.split()
                    soluton = float(s[2])
                    samples = float(s[8])
                if 'final model fit std. dev. (samples) range:' in line:
                    s = line.split()
                    rg = float(s[7])
                    az = float(s[9])
    # 没有选到控制点
    if soluton == 0 or samples == 0 or rg == 0 or az == 0:
        flag = 2
    elif rg > 0.2 or az > 0.2:
        flag = 1
    return flag

def Check_SLC_cor(cor_qu):
    """
    Function:
      根据拟合的结果确认是否满足配准条件
    Author:
      csuhuacan@163.com,2023.11.17
    Parameters:
      cor_qu:配准质量文件
    Returns: 
      flag:0(无需精化),1(精度不好，选的点太少),2(没有选到控制点)
    Raises:
      KeyError - raises an exception 
    """
    soluton = 0
    samples = 0
    rg = 0
    az = 0
    flag = 0
    with open(cor_qu) as f:
            for line in f:
                if 'final solution:' in line and 'offset estimates accepted out of' in line:
                    s = line.split()
                    soluton = float(s[2])
                    samples = float(s[8])
                if 'final model fit std. dev. (samples) range:' in line:
                    s = line.split()
                    rg = float(s[7])
                    az = float(s[9])
    # 没有选到控制点
    if soluton == 0 or samples == 0 or rg == 0 or az == 0:
        flag = 2
    elif rg > 0.1 or az > 0.1:
        flag = 1
    return flag

## 执行python和gamma程序，实现InSAR 生成DEM
if __name__ == '__main__':
    ## 设置输入输出路径
    SLC_path = './SLC/'
    DEM_path = './AL_DTM/'
    intf_path = './intf/'

    ## 循环进行批量处理
    num = read_file_as_str('./SLC/images')
    sec_fid = open('./SLC/second_cor.txt','w')
    for j in range(0,num.shape[0]):
        i = num[j]
        if not os.path.exists(intf_path + i[0]):
            os.makedirs(intf_path + i[0]) 
        
        
        ###############################################################################################
        ## 参数设置----SLC参数
        a = os.listdir(SLC_path + i[0]) 
        inList = [name for name in os.listdir(SLC_path + i[0] ) if 'LT1AB' in name]
        if len(inList)==1:
          slc1 = SLC_path + i[0] + '/' + i[0] + '.A.slc'
          slc2 = SLC_path + i[0] + '/' + i[0] + '.B.slc'
          slc2r = intf_path + i[0] + '/' + i[0] + '.B.slc'
          temp_slc =  intf_path + i[0] + '/'  + 'temp.B.slc'
          slc1_par = SLC_path + i[0] + '/' + i[0] + '.A.slc_edit.par'
          slc2_par = SLC_path + i[0] + '/' + i[0] + '.B.slc_edit.par'
          slc1_par0 = SLC_path + i[0] + '/' + i[0] + '.A.slc0.par'
          slc2_par0 = SLC_path + i[0] + '/' + i[0] + '.B.slc0.par'
          slc2r_par = intf_path + i[0] + '/' + i[0] + '.B.slc_edit.par'
          temp_slc_par = intf_path + i[0] + '/' + 'temp.B.slc.par'
        elif len(inList)==0:
            slc1 = SLC_path + i[0] + '/' + i[0] + '.B.slc'
            slc2 = SLC_path + i[0] + '/' + i[0] + '.A.slc'
            slc2r = intf_path + i[0] + '/' + i[0] + '.A.slc'
            temp_slc =  intf_path + i[0] + '/'  + 'temp.A.slc'
            slc1_par = SLC_path + i[0] + '/' + i[0] + '.B.slc_edit.par'
            slc2_par = SLC_path + i[0] + '/' + i[0] + '.A.slc_edit.par'
            slc1_par0 = SLC_path + i[0] + '/' + i[0] + '.B.slc0.par'
            slc2_par0 = SLC_path + i[0] + '/' + i[0] + '.A.slc0.par'
            slc2r_par = intf_path + i[0] + '/' + i[0] + '.A.slc_edit.par'
            temp_slc_par = intf_path + i[0] + '/' + 'temp.A.slc_edit.par'
        
            
        ## 参数设置----外部DEM参数
        DEM = DEM_path + 'DTM.dem'
        DEM_par = DEM_path + 'DTM.dem.par'


        ########################################################################################
        #######################            干涉模块               ###############################
        ## 参数设置
        ## 多视参数
        orbit_es = 0
        rlks = 4;  azlks = 4        #距离和方位像多视窗口
        MLI1 = intf_path + i[0] + '/' + i[0] + '.A.' + str(rlks) + '.mli'
        MLI2 = intf_path + i[0] + '/' + i[0] + '.B.' + str(rlks) + '.mli'
        MLI1_par = intf_path + i[0] + '/' + i[0] + '.A.' + str(rlks) + '.mli.par'
        MLI2_par = intf_path + i[0] + '/' + i[0] + '.B.' + str(rlks) + '.mli.par'
        interf = intf_path + i[0] + '/' + i[0] + '.AB.int'
        flt_intf =  intf_path + i[0] + '/' + i[0] + '.AB.flt'
        base = intf_path + i[0] + '/' + i[0] + '.AB.base'
        base_perp = intf_path + i[0] + '/' + i[0] + '.AB.base.perp'
        cc = intf_path + i[0] + '/' + i[0] + '.AB.' + str(rlks) + '.cc'
        ## 多视
        string = 'multi_look ' + slc1 + ' ' + slc1_par + ' ' + MLI1 + ' ' + MLI1_par + ' ' + str(rlks) + ' ' + str(azlks)
        os.system(string)
        REF_MLIPAR = ReadSlcPar(MLI1_par)

        ########################################################################################
        #######################            地理编码模块               ###########################
        ## 参数设置----地理编码
        DEM_utm = intf_path + i[0] + '/' + 'EQA.dem'
        DEM_utm_par = intf_path + i[0] + '/' + 'EQA.dem.par'
        simsar_utm = intf_path + i[0] + '/' + 'Simsar.utm'
        simsar_radar = intf_path + i[0] + '/' + 'Simsar.radar'
        LT_ori = intf_path + i[0] + '/' + i[0] + '.A.lt'
        LT_final = intf_path + i[0] + '/' + i[0] + '.A.lt.fine'
        DEM_radar = intf_path + i[0] + '/' + i[0] + '.A.dem'
        DEM_radar_SLC = intf_path + i[0] + '/' + i[0] + '.A_SLC.dem'
        diff_par = intf_path + i[0] + '/' + i[0] + '.diff_par'
        mli_utm = intf_path + i[0] + '/' + i[0] + '.A.' + str(rlks) + '.mli.utm'
        mli_utm_tif = intf_path + i[0] + '/' + i[0] + '.A.' + str(rlks) + '.mli.utm.tif'
        geo_qu = intf_path + i[0] + '/' + 'geocode.coreg_quality'
        ls_map = intf_path + i[0] + '/' + i[0] + '.A.ls.map'
        ## 建立初始查找表
        string = 'gc_map ' + MLI1_par + ' - ' + DEM_par + ' ' + DEM + ' ' + DEM_utm_par + ' ' + DEM_utm + ' ' + LT_ori + ' - - ' + simsar_utm + ' - - - - - ' + ls_map
        os.system(string)
        ## 将模拟的SAR强度编码到地理坐标系下
        ddem_par = ReadDemPar(DEM_utm_par)
        string = 'geocode ' + LT_ori + ' ' + simsar_utm + ' ' + str(ddem_par.width) + ' ' + simsar_radar + ' ' + str(REF_MLIPAR.range_samples) + ' ' + str(REF_MLIPAR.azimuth_lines) + ' 0 0 '
        os.system(string)
        ## 精细化查找表
        string = 'create_diff_par ' + MLI1_par + ' - ' + diff_par + ' 1 <create_offset.in'
        os.system(string)
        string = 'init_offsetm ' + MLI1 + ' ' + simsar_radar + ' ' + diff_par
        os.system(string)
        string = 'offset_pwrm ' + MLI1 + ' ' + simsar_radar + ' ' + diff_par + ' offsm snrm 1024 1024 offsetm 1 32 32 0.3'  
        os.system(string)
        string = 'offset_fitm ' + 'offsm snrm ' +  diff_par + ' coffs coffsets 0.3 6 > ' + geo_qu
        os.system(string)
        string = 'offset_pwrm ' + MLI1 + ' ' + simsar_radar + ' ' + diff_par + ' offsm snrm 256 256 offsetm 1 256 256 0.3'  
        os.system(string)
        string = 'offset_fitm ' + 'offsm snrm ' +  diff_par + ' coffs coffsets 0.3 6 > ' + geo_qu
        os.system(string)
       
        ## 通过读取geocode.coreg_quality判断地理编码质量，如果地理编码错误则重新进行编码   
        flag = Check_geocode(geo_qu)
        if flag == 1 or flag == 2:
          continue
        os.remove('offsetm'); os.remove('offsm');    os.remove('snrm');  os.remove('coffs');   os.remove('coffsets');  
        ## 精细化查找表
        string = 'gc_map_fine ' + LT_ori + ' ' + str(ddem_par.width) + ' ' + diff_par + ' ' + LT_final + ' 0'
        os.system(string)
        ## 将外部DEM编码到雷达坐标系下
        string = 'geocode ' + LT_final + ' ' + DEM_utm + ' ' + str(ddem_par.width) + ' ' + DEM_radar + ' ' + str(REF_MLIPAR.range_samples) + ' ' + str(REF_MLIPAR.azimuth_lines) + ' 1 0'
        os.system(string)
        string = 'rashgt ' + DEM_radar + ' - ' + str(REF_MLIPAR.range_samples) + ' - - - - - - - - - ' + DEM_radar + '.tif'
        os.system(string)
        dSLC = ReadSlcPar(slc1_par)
        string = 'resamp_image ' + DEM_radar + ' ' + str(REF_MLIPAR.range_samples) + ' ' + str(rlks) + ' ' + str(azlks) + ' ' + DEM_radar_SLC + ' ' + str(dSLC.range_samples) + ' ' + str(dSLC.azimuth_lines)
        os.system(string)

        ######################################################################################
        #######################            
        MLI1_LT_TEMP =  intf_path + i[0] + '/' + i[0] + '.cor.lt.tmp'
        MLI1_LT =  intf_path + i[0] + '/' + i[0] + '.cor.lt'
        MLI1_LT_fine =  intf_path + i[0] + '/' + i[0] + '.cor.lt_fine'
        MLI1_sim = intf_path + i[0] + '/' + i[0] + '.cor.sim'
        diff_par_cor = intf_path + i[0] + '/' + i[0] + '.cor.diff_par'
        cor_qu = intf_path + i[0] + '/' + 'SLC.coreg_quality'
        off_par = intf_path + i[0] + '/' + i[0] + '.AB.off'
        offs = intf_path + i[0] + '/' +  'offs'
        snrs = intf_path + i[0] + '/' + 'snr'
        offsets = intf_path + i[0] + '/' + 'offsets'
        coffs = intf_path + i[0] + '/' + i[0] + '.AB.coffs'
        coffsets = intf_path + i[0] + '/' + i[0] + '.AB.coffsets'
        th = 0.5;   mpoly = 6                                                       #th,mpoly：阈值和多项式个数

        # # ## 多视
        string = 'multi_look ' + slc1 + ' ' + slc1_par + ' ' + MLI1 + ' ' + MLI1_par + ' ' + str(1) + ' ' + str(1)
        os.system(string)
        REF_MLIPAR = ReadSlcPar(MLI1_par)
        string = 'multi_look ' + slc2 + ' ' + slc2_par + ' ' + MLI2 + ' ' + MLI2_par + ' ' + str(1) + ' ' + str(1)
        os.system(string)
        MLI_MLIPAR = ReadSlcPar(MLI2_par)

        string = 'rdc_trans ' + MLI1_par + ' ' + DEM_radar_SLC + ' ' + MLI2_par + ' ' + MLI1_LT_TEMP
        os.system(string)
        string = 'replace_values ' + MLI1_LT_TEMP + ' nan 0.0 ' + MLI1_LT + ' ' + str(REF_MLIPAR.range_samples) + ' 0 2'
        os.system(string)


        LT0 = freadSLC(MLI1_LT,'>f',REF_MLIPAR.azimuth_lines)
        x = np.linspace(0,LT0.shape[1]-1,LT0.shape[1])
        y = np.linspace(0,LT0.shape[0]-1,LT0.shape[0])
        X,Y = np.meshgrid(x,y)

        temp_data = np.zeros([LT0.shape[0] * LT0.shape[1]*2,1],dtype='>f')
        temp_data[0:temp_data.shape[0]:2] = ((LT0.real - X)/2 + X).reshape(X.shape[0] * X.shape[1],1)
        temp_data[1:temp_data.shape[0]:2] = ((LT0.imag-Y)/2 + Y).reshape(Y.shape[0] * Y.shape[1],1)
        temp_data = temp_data.astype('>f')
        # c = rslc2 - rslc3    # 修改
        f = open(MLI1_LT, 'wb')
        f.write(temp_data)
        f.close()
        del(temp_data); del(X); del(Y); del(LT0)


        string = 'geocode ' + MLI1_LT + ' ' + MLI1 + ' ' + str(REF_MLIPAR.range_samples) + ' ' + MLI1_sim + ' ' + str(MLI_MLIPAR.range_samples) + ' ' + str(MLI_MLIPAR.azimuth_lines) + ' 0 0 ' 
        os.system(string)

        ## 精细化查找表
        string = 'create_diff_par ' + MLI2_par + ' - ' + diff_par_cor + ' 1 0'
        os.system(string)
        string = 'init_offsetm ' + MLI1_sim + ' ' + MLI2 + ' ' + diff_par + ' ' + str(2) + ' ' + str(2) + ' - - - - - ' + str(1024) 
        os.system(string)
        string = 'offset_pwrm ' + MLI1_sim + ' ' + MLI2 + ' ' + diff_par_cor + ' offsm snrm 1024 1024 offsetm 1 32 32 0.3'  
        os.system(string)
        string = 'offset_fitm ' + 'offsm snrm ' +  diff_par_cor + ' coffs coffsets 0.3 6 > ' + cor_qu
        os.system(string)
        string = 'offset_pwrm ' + MLI1_sim + ' ' + MLI2 + ' ' + diff_par_cor + ' offsm snrm 256 256 offsetm 1 256 256 0.3'  
        os.system(string)
        string = 'offset_fitm ' + 'offsm snrm ' +  diff_par_cor + ' coffs coffsets 0.3 6 > ' + cor_qu
        os.system(string)

        ## 精细化查找表
        string = 'gc_map_fine ' + MLI1_LT + ' ' + str(REF_MLIPAR.range_samples) + ' ' + diff_par_cor + ' ' + MLI1_LT_fine + ' 1'
        os.system(string)
        string = 'SLC_interp_lt ' + slc2 + ' ' + slc1_par + ' ' + slc2_par + ' ' + MLI1_LT_fine + ' ' + MLI1_par + ' ' + MLI2_par + ' - ' + temp_slc + ' ' + temp_slc_par + ' 1024'
        os.system(string)

        string = 'create_offset ' + slc1_par + ' ' + slc2_par + ' ' + off_par + ' <create_offset.in'
        os.system(string)
        string = ('offset_pwr ' + slc1 + ' ' + temp_slc + ' ' + slc1_par + ' ' + temp_slc_par + ' ' + off_par + ' ' + offs + ' ' + snrs 
                + ' ' + str(512)  + ' ' + str(512) + ' ' + offsets + ' 1 ' + '16' + ' ' + '16' + ' ' + str(th))   
        os.system(string)
        string = 'offset_fit ' + offs + ' ' + snrs + ' ' + off_par + ' ' +coffs + ' ' + coffsets + ' ' + str(th) + ' ' + str(mpoly) + ' 0 >>' + cor_qu
        os.system(string)

        string = ('offset_pwr ' + slc1 + ' ' + temp_slc + ' ' + slc1_par + ' ' + temp_slc_par + ' ' + off_par + ' ' + offs + ' ' + snrs 
                + ' ' + str(256)  + ' ' + str(256) + ' ' + offsets + ' 1 ' + '256' + ' ' + '256' + ' ' + str(th))   
        os.system(string)
        ## 整景配准
        string = 'offset_fit ' + offs + ' ' + snrs + ' ' + off_par + ' ' +coffs + ' ' + coffsets + ' ' + str(th) + ' ' + str(mpoly) + ' 0 >>' + cor_qu
        os.system(string)

        string = 'SLC_interp_lt ' + slc2 + ' ' + slc1_par + ' ' + slc2_par + ' ' + MLI1_LT_fine + ' ' + MLI1_par + ' ' + MLI2_par + ' ' + off_par + ' ' + slc2r + ' ' + slc2r_par + ' 1024'
        os.system(string)