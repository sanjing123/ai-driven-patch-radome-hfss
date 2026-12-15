$begin 'Profile'
	$begin 'ProfileGroup'
		MajorVer=2023
		MinorVer=1
		Name='Solution Process'
		$begin 'StartInfo'
			I(1, 'Start Time', '12/15/2026 18:12:12')
			I(1, 'Host', 'LAPTOP-C1GU598F')
			I(1, 'Processor', '16')
			I(1, 'OS', 'NT 10.0')
			I(1, 'Product', 'HFSS Version 2023.1.0')
		$end 'StartInfo'
		$begin 'TotalInfo'
			I(1, 'Elapsed Time', '00:15:16')
			I(1, 'ComEngine Memory', '177 M')
		$end 'TotalInfo'
		GroupOptions=8
		TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'Executing From\', \'F:\\\\Program Files\\\\AnsysEM\\\\v231\\\\Win64\\\\HFSSCOMENGINE.exe\')', false, true)
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='HPC'
			$begin 'StartInfo'
				I(1, 'Type', 'Auto')
				I(1, 'MPI Vendor', 'Intel')
				I(1, 'MPI Version', '2018')
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(0, ' ')
			$end 'TotalInfo'
			GroupOptions=0
			TaskDataOptions(Memory=8)
			ProfileItem('Machine', 0, 0, 0, 0, 0, 'I(5, 1, \'Name\', \'LAPTOP-C1GU598F\', 1, \'Memory\', \'15.4 GB\', 3, \'RAM Limit\', 90, \'%f%%\', 2, \'Cores\', 4, false, 1, \'Free Disk Space\', \'4.43 GB\')', false, true)
		$end 'ProfileGroup'
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'Allow off core\', \'True\')', false, true)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'Solution Basis Order\', \'1\')', false, true)
		ProfileItem('Design Validation', 0, 0, 0, 0, 0, 'I(1, 0, \'Elapsed time : 00:00:00 , HFSS ComEngine Memory : 176 M\')', false, true)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Perform full validations with standard port validations\')', false, true)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='Initial Meshing'
			$begin 'StartInfo'
				I(1, 'Time', '12/15/2026 18:12:13')
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(1, 'Elapsed Time', '00:00:23')
			$end 'TotalInfo'
			GroupOptions=4
			TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
			ProfileItem('Stitch', 9, 0, 10, 0, 327392, 'I(1, 2, \'Triangles\', 9348, false)', true, true)
			ProfileItem('Mesh', 6, 0, 6, 0, 327392, 'I(2, 1, \'Type\', \'Classic\', 2, \'Tetrahedra\', 28689, false)', true, true)
			ProfileItem('Post', 3, 0, 2, 0, 327392, 'I(2, 2, \'Tetrahedra\', 38019, false, 2, \'Cores\', 1, false)', true, true)
			ProfileItem('Lambda Refine', 0, 0, 0, 0, 61504, 'I(2, 2, \'Tetrahedra\', 39911, false, 2, \'Cores\', 1, false)', true, true)
			ProfileItem('Simulation Setup', 0, 0, 0, 0, 128768, 'I(1, 1, \'Disk\', \'0 Bytes\')', true, true)
			ProfileItem('Port Adapt', 0, 0, 0, 0, 142764, 'I(2, 2, \'Tetrahedra\', 39602, false, 1, \'Disk\', \'41.3 KB\')', true, true)
			ProfileItem('Port Refine', 1, 0, 1, 0, 60396, 'I(2, 2, \'Tetrahedra\', 40214, false, 2, \'Cores\', 1, false)', true, true)
		$end 'ProfileGroup'
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='Adaptive Meshing'
			$begin 'StartInfo'
				I(1, 'Time', '12/15/2026 18:12:37')
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(1, 'Elapsed Time', '00:14:51')
			$end 'TotalInfo'
			GroupOptions=4
			TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 1'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 0, 0, 0, 0, 136684, 'I(2, 2, \'Tetrahedra\', 39762, false, 1, \'Disk\', \'15.1 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.338e-02 and propagation constant is   1.611e+02\')', false, true)
				ProfileItem('Matrix Assembly', 1, 0, 5, 0, 520720, 'I(3, 2, \'Tetrahedra\', 39762, false, 2, \'WavePort_Feed_50ohm Triangles\', 87, false, 1, \'Disk\', \'0 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 8, 0, 28, 0, 1956972, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 254037, false, 3, \'Matrix bandwidth\', 22.1389, \'%5.1f\', 1, \'Disk\', \'1.55 KB\')', true, true)
				ProfileItem('Field Recovery', 0, 0, 2, 0, 1956972, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'5.04 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 162484, 'I(1, 0, \'Adaptive Pass 1\')', true, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 2'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 2, 0, 2, 0, 78580, 'I(2, 2, \'Tetrahedra\', 52145, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 1, 0, 1, 0, 166400, 'I(2, 2, \'Tetrahedra\', 51294, false, 1, \'Disk\', \'23.5 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.322e-02 and propagation constant is   1.611e+02\')', false, true)
				ProfileItem('Matrix Assembly', 2, 0, 6, 0, 659584, 'I(3, 2, \'Tetrahedra\', 51294, false, 2, \'WavePort_Feed_50ohm Triangles\', 93, false, 1, \'Disk\', \'401 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 15, 0, 54, 0, 3054992, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 328659, false, 3, \'Matrix bandwidth\', 22.1019, \'%5.1f\', 1, \'Disk\', \'2 Bytes\')', true, true)
				ProfileItem('Field Recovery', 0, 0, 2, 0, 3054992, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.42 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 162592, 'I(1, 0, \'Adaptive Pass 2\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 1.03021, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 3'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 3, 0, 3, 0, 90540, 'I(2, 2, \'Tetrahedra\', 67535, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 1, 0, 1, 0, 193796, 'I(2, 2, \'Tetrahedra\', 65795, false, 1, \'Disk\', \'28.8 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.241e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 2, 0, 8, 0, 829928, 'I(3, 2, \'Tetrahedra\', 65795, false, 2, \'WavePort_Feed_50ohm Triangles\', 148, false, 1, \'Disk\', \'2.31 KB\')', true, true)
				ProfileItem('Matrix Solve', 27, 0, 96, 0, 4758528, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 422511, false, 3, \'Matrix bandwidth\', 22.0594, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, true)
				ProfileItem('Field Recovery', 1, 0, 3, 0, 4758528, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'3.1 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163552, 'I(1, 0, \'Adaptive Pass 3\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.481211, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 4'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 3, 0, 3, 0, 105136, 'I(2, 2, \'Tetrahedra\', 87277, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 1, 0, 1, 0, 241864, 'I(2, 2, \'Tetrahedra\', 84036, false, 1, \'Disk\', \'36.6 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.210e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 3, 0, 9, 0, 1042904, 'I(3, 2, \'Tetrahedra\', 84036, false, 2, \'WavePort_Feed_50ohm Triangles\', 202, false, 1, \'Disk\', \'2.27 KB\')', true, true)
				ProfileItem('Matrix Solve', 36, 0, 129, 0, 6320388, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 541295, false, 3, \'Matrix bandwidth\', 22.0104, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, true)
				ProfileItem('Field Recovery', 1, 0, 4, 0, 6320388, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'3.91 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163556, 'I(1, 0, \'Adaptive Pass 4\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.380611, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 5'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 3, 0, 3, 0, 125828, 'I(2, 2, \'Tetrahedra\', 112492, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 2, 0, 2, 0, 286404, 'I(2, 2, \'Tetrahedra\', 107082, false, 1, \'Disk\', \'46.8 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.211e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 4, 0, 12, 0, 1313740, 'I(3, 2, \'Tetrahedra\', 107082, false, 2, \'WavePort_Feed_50ohm Triangles\', 226, false, 1, \'Disk\', \'1.04 KB\')', true, true)
				ProfileItem('Matrix Solve', 46, 0, 164, 0, 7890612, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 691493, false, 3, \'Matrix bandwidth\', 21.9787, \'%5.1f\', 1, \'Disk\', \'4 Bytes\')', true, true)
				ProfileItem('Field Recovery', 1, 0, 5, 0, 7890612, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'4.88 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163572, 'I(1, 0, \'Adaptive Pass 5\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.175772, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 6'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 5, 0, 5, 0, 153584, 'I(2, 2, \'Tetrahedra\', 144618, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 2, 0, 2, 0, 355732, 'I(2, 2, \'Tetrahedra\', 136673, false, 1, \'Disk\', \'59.2 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.209e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 5, 0, 15, 0, 1658240, 'I(3, 2, \'Tetrahedra\', 136673, false, 2, \'WavePort_Feed_50ohm Triangles\', 240, false, 1, \'Disk\', \'591 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 68, 0, 225, 0, 8424492, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 883839, false, 3, \'Matrix bandwidth\', 21.9653, \'%5.1f\', 1, \'Disk\', \'1 Bytes\')', true, true)
				ProfileItem('Field Recovery', 2, 0, 5, 0, 8424492, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'6.16 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163680, 'I(1, 0, \'Adaptive Pass 6\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.105983, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 7'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 5, 0, 5, 0, 161492, 'I(2, 2, \'Tetrahedra\', 165243, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 3, 0, 3, 0, 389560, 'I(2, 2, \'Tetrahedra\', 155657, false, 1, \'Disk\', \'70.3 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.192e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 5, 0, 14, 0, 1889472, 'I(3, 2, \'Tetrahedra\', 155657, false, 2, \'WavePort_Feed_50ohm Triangles\', 251, false, 1, \'Disk\', \'457 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 73, 0, 257, 0, 9562812, 'I(5, 1, \'Type\', \'DCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 1007355, false, 3, \'Matrix bandwidth\', 21.9572, \'%5.1f\', 1, \'Disk\', \'2 Bytes\')', true, true)
				ProfileItem('Field Recovery', 3, 0, 6, 0, 9562812, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'5.42 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163700, 'I(1, 0, \'Adaptive Pass 7\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.0513851, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 8'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 5, 0, 5, 0, 174656, 'I(2, 2, \'Tetrahedra\', 184911, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 3, 0, 3, 0, 449136, 'I(2, 2, \'Tetrahedra\', 173827, false, 1, \'Disk\', \'73.1 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.182e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 6, 0, 16, 0, 2109340, 'I(3, 2, \'Tetrahedra\', 173827, false, 2, \'WavePort_Feed_50ohm Triangles\', 265, false, 1, \'Disk\', \'604 Bytes\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Switching to mixed precision to save memory\\\
\')', false, true)
				ProfileItem('Matrix Solve', 92, 0, 293, 0, 7991088, 'I(5, 1, \'Type\', \'MCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 1125545, false, 3, \'Matrix bandwidth\', 21.9506, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, true)
				ProfileItem('Field Recovery', 2, 0, 5, 0, 7991088, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'5.71 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163708, 'I(1, 0, \'Adaptive Pass 8\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.0236701, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 9'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 4, 0, 4, 0, 176756, 'I(2, 2, \'Tetrahedra\', 198721, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 3, 0, 3, 0, 477144, 'I(2, 2, \'Tetrahedra\', 186672, false, 1, \'Disk\', \'75 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.184e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 5, 0, 15, 0, 2263904, 'I(3, 2, \'Tetrahedra\', 186672, false, 2, \'WavePort_Feed_50ohm Triangles\', 270, false, 1, \'Disk\', \'287 Bytes\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Switching to mixed precision to save memory\\\
\')', false, true)
				ProfileItem('Matrix Solve', 91, 0, 299, 0, 8263692, 'I(5, 1, \'Type\', \'MCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 1208989, false, 3, \'Matrix bandwidth\', 21.9486, \'%5.1f\', 1, \'Disk\', \'2 Bytes\')', true, true)
				ProfileItem('Field Recovery', 2, 0, 6, 0, 8263692, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'5.41 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 163720, 'I(1, 0, \'Adaptive Pass 9\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.0151945, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 10'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 9, 0, 9, 0, 251460, 'I(2, 2, \'Tetrahedra\', 254723, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 4, 0, 4, 0, 576208, 'I(2, 2, \'Tetrahedra\', 239239, false, 1, \'Disk\', \'81.1 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.207e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 7, 0, 20, 0, 2880820, 'I(3, 2, \'Tetrahedra\', 239239, false, 2, \'WavePort_Feed_50ohm Triangles\', 301, false, 1, \'Disk\', \'1.38 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Switching to mixed precision to save memory\\\
\')', false, true)
				ProfileItem('Matrix Solve', 159, 0, 533, 0, 10270268, 'I(5, 1, \'Type\', \'MCS\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 1549407, false, 3, \'Matrix bandwidth\', 21.9536, \'%5.1f\', 1, \'Disk\', \'2 Bytes\')', true, true)
				ProfileItem('Field Recovery', 3, 0, 6, 0, 10270268, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'10.7 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 146564, 'I(1, 0, \'Adaptive Pass 10\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.0105825, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 11'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 14, 0, 14, 0, 318176, 'I(2, 2, \'Tetrahedra\', 326500, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 7, 0, 7, 0, 732660, 'I(2, 2, \'Tetrahedra\', 306999, false, 1, \'Disk\', \'104 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.191e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 11, 0, 29, 0, 3648592, 'I(3, 2, \'Tetrahedra\', 306999, false, 2, \'WavePort_Feed_50ohm Triangles\', 324, false, 1, \'Disk\', \'908 Bytes\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Switching to mixed precision to save memory\\\
\')', false, true)
			$end 'ProfileGroup'
		$end 'ProfileGroup'
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='Simulation Summary'
			$begin 'StartInfo'
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(0, ' ')
			$end 'TotalInfo'
			GroupOptions=0
			TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
			ProfileItem('Design Validation', 0, 0, 0, 0, 0, 'I(2, 1, \'Elapsed Time\', \'00:00:00\', 1, \'Total Memory\', \'176 MB\')', false, true)
			ProfileItem('Initial Meshing', 0, 0, 0, 0, 0, 'I(2, 1, \'Elapsed Time\', \'00:00:23\', 1, \'Total Memory\', \'320 MB\')', false, true)
			ProfileItem('Adaptive Meshing', 0, 0, 0, 0, 0, 'I(5, 1, \'Elapsed Time\', \'00:14:51\', 1, \'Average memory/process\', \'9.79 GB\', 1, \'Max memory/process\', \'9.79 GB\', 2, \'Total number of processes\', 1, false, 2, \'Total number of cores\', 4, false)', false, true)
			ProfileFootnote('I(3, 2, \'Max solved tets\', 239239, false, 2, \'Max matrix size\', 1549407, false, 1, \'Matrix bandwidth\', \'22.1\')', 0)
		$end 'ProfileGroup'
		ProfileFootnote('I(2, 1, \'Stop Time\', \'12/15/2026 18:27:29\', 1, \'Status\', \'Engine Detected Error\')', 2)
	$end 'ProfileGroup'
	$begin 'ProfileGroup'
		MajorVer=2023
		MinorVer=1
		Name='Solution Process'
		$begin 'StartInfo'
			I(1, 'Start Time', '12/15/2026 18:33:01')
			I(1, 'Host', 'LAPTOP-C1GU598F')
			I(1, 'Processor', '16')
			I(1, 'OS', 'NT 10.0')
			I(1, 'Product', 'HFSS Version 2023.1.0')
		$end 'StartInfo'
		$begin 'TotalInfo'
			I(1, 'Elapsed Time', '00:09:01')
			I(1, 'ComEngine Memory', '172 M')
		$end 'TotalInfo'
		GroupOptions=8
		TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'Executing From\', \'F:\\\\Program Files\\\\AnsysEM\\\\v231\\\\Win64\\\\HFSSCOMENGINE.exe\')', false, true)
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='HPC'
			$begin 'StartInfo'
				I(1, 'Type', 'Auto')
				I(1, 'MPI Vendor', 'Intel')
				I(1, 'MPI Version', '2018')
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(0, ' ')
			$end 'TotalInfo'
			GroupOptions=0
			TaskDataOptions(Memory=8)
			ProfileItem('Machine', 0, 0, 0, 0, 0, 'I(5, 1, \'Name\', \'LAPTOP-C1GU598F\', 1, \'Memory\', \'15.4 GB\', 3, \'RAM Limit\', 90, \'%f%%\', 2, \'Cores\', 8, false, 1, \'Free Disk Space\', \'4.39 GB\')', false, true)
		$end 'ProfileGroup'
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'Allow off core\', \'True\')', false, true)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'Solution Basis Order\', \'1\')', false, true)
		ProfileItem('Design Validation', 0, 0, 0, 0, 0, 'I(1, 0, \'Elapsed time : 00:00:00 , HFSS ComEngine Memory : 146 M\')', false, true)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Perform full validations with standard port validations\')', false, true)
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='Adaptive Meshing'
			$begin 'StartInfo'
				I(1, 'Time', '12/15/2026 18:33:02')
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(1, 'Elapsed Time', '00:02:57')
			$end 'TotalInfo'
			GroupOptions=4
			TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 11'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 13, 0, 13, 0, 318144, 'I(2, 2, \'Tetrahedra\', 326500, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 6, 0, 6, 0, 732068, 'I(2, 2, \'Tetrahedra\', 306999, false, 1, \'Disk\', \'104 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.191e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 9, 0, 26, 0, 3653692, 'I(3, 2, \'Tetrahedra\', 306999, false, 2, \'WavePort_Feed_50ohm Triangles\', 324, false, 1, \'Disk\', \'908 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 22, 0, 150, 0, 5158188, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 8, false, 2, \'Matrix size\', 1987971, false, 3, \'Matrix bandwidth\', 21.9601, \'%5.1f\', 3, \'Iterations\', 11, \'%5.1f\', 1, \'Disk\', \'794 Bytes\')', true, true)
				ProfileItem('Field Recovery', 3, 0, 11, 0, 5158188, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'13.7 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 158892, 'I(1, 0, \'Adaptive Pass 11\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.006337, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 12'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 9, 0, 9, 0, 300248, 'I(2, 2, \'Tetrahedra\', 352311, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 6, 0, 6, 0, 791544, 'I(2, 2, \'Tetrahedra\', 331357, false, 1, \'Disk\', \'110 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.180e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 11, 0, 29, 0, 3957468, 'I(3, 2, \'Tetrahedra\', 331357, false, 2, \'WavePort_Feed_50ohm Triangles\', 345, false, 1, \'Disk\', \'911 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 24, 0, 164, 0, 5693704, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 8, false, 2, \'Matrix size\', 2146199, false, 3, \'Matrix bandwidth\', 21.9569, \'%5.1f\', 3, \'Iterations\', 10, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, true)
				ProfileItem('Field Recovery', 3, 0, 11, 0, 5693704, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'9.76 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 159164, 'I(1, 0, \'Adaptive Pass 12\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.00299148, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Adaptive Pass 13'
				$begin 'StartInfo'
					I(1, 'Frequency', '9.4GHz')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(0, ' ')
				$end 'TotalInfo'
				GroupOptions=0
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('Adaptive Refine', 10, 0, 10, 0, 328556, 'I(2, 2, \'Tetrahedra\', 386630, false, 2, \'Cores\', 1, false)', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('Simulation Setup ', 8, 0, 8, 0, 849128, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'119 KB\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.186e-02 and propagation constant is   1.612e+02\')', false, true)
				ProfileItem('Matrix Assembly', 11, 0, 30, 0, 4350520, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'982 Bytes\')', true, true)
				ProfileItem('Matrix Solve', 27, 0, 184, 0, 6204936, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 8, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 10, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, true)
				ProfileItem('Field Recovery', 3, 0, 12, 0, 6204936, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'11.3 MB\')', true, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 159140, 'I(1, 0, \'Adaptive Pass 13\')', true, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 3, \'Max Mag. Delta S\', 0.00212743, \'%.5f\')', false, true)
			$end 'ProfileGroup'
			ProfileFootnote('I(1, 0, \'Adaptive Passes converged\')', 0)
		$end 'ProfileGroup'
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='Frequency Sweep'
			$begin 'StartInfo'
				I(1, 'Time', '12/15/2026 18:36:00')
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(1, 'Elapsed Time', '00:06:02')
			$end 'TotalInfo'
			GroupOptions=4
			TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
			ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 1, \'HPC\', \'Enabled\')', false, true)
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Solution - Sweep_9p1_9p7_Overview'
				$begin 'StartInfo'
					I(0, 'Interpolating HFSS Frequency Sweep, Solving Distributed - up to 2 frequencies in parallel')
					I(1, 'Time', '12/15/2026 18:36:00')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(1, 'Elapsed Time', '00:03:42')
				$end 'TotalInfo'
				GroupOptions=4
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'From 9.1GHz to 9.7GHz, 121 Frequencies\')', false, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.7GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:11')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #1\')', false, true)
					ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
					ProfileItem('Simulation Setup ', 6, 0, 6, 0, 837264, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 15, 0, 38, 0, 4325052, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 49, 0, 189, 0, 5003796, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 10, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.202e-02 and propagation constant is   1.693e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5003796, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.1GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:10')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #1\')', false, true)
					ProfileItem('Simulation Setup ', 6, 0, 6, 0, 837156, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 15, 0, 38, 0, 4324476, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'14 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 46, 0, 177, 0, 4996428, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 8, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.172e-02 and propagation constant is   1.530e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 1, 0, 4996428, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 1, Frequency: 9.7GHz; Additional basis points are needed before the interpolation error can be computed.\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 2, Frequency: 9.1GHz; Additional basis points are needed before the interpolation error can be computed.\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Frequency: 9.4GHz has already been solved\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 3, Frequency: 9.4GHz; S Matrix Error = 148.905%\')', false, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.55GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:13')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #2\')', false, true)
					ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
					ProfileItem('Simulation Setup ', 8, 0, 8, 0, 837508, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 14, 0, 36, 0, 4325364, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 49, 0, 187, 0, 5336428, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.194e-02 and propagation constant is   1.653e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5336428, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.25GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:13')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #2\')', false, true)
					ProfileItem('Simulation Setup ', 8, 0, 8, 0, 837668, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 14, 0, 37, 0, 4325380, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'7 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 48, 0, 188, 0, 5274644, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.178e-02 and propagation constant is   1.571e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 1, 0, 5274644, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 4, Frequency: 9.55GHz; S Matrix Error =   6.724%\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 5, Frequency: 9.25GHz; S Matrix Error =   0.615%\')', false, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 133320, 'I(1, 0, \'Frequency Group #2; Interpolating frequency sweep\')', true, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.175GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:07')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #3\')', false, true)
					ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
					ProfileItem('Simulation Setup ', 8, 0, 8, 0, 837176, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 14, 0, 37, 0, 4330296, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'13 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 43, 0, 167, 0, 5473296, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 8, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.175e-02 and propagation constant is   1.551e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5473296, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.325GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:08')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #3\')', false, true)
					ProfileItem('Simulation Setup ', 7, 0, 7, 0, 837088, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 14, 0, 37, 0, 4324300, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'5 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 44, 0, 170, 0, 5353212, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.182e-02 and propagation constant is   1.592e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5353212, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 6, Frequency: 9.175GHz; S Matrix Error =   0.010%; Secondary solver criterion is not converged\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 7, Frequency: 9.325GHz; Scattering matrix quantities converged; Passive within tolerance\')', false, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 91272, 'I(1, 0, \'Frequency Group #3; Interpolating frequency sweep\')', true, true)
				ProfileFootnote('I(1, 0, \'Interpolating sweep converged and is passive\')', 0)
				ProfileFootnote('I(1, 0, \'HFSS: Distributed Interpolating sweep\')', 0)
			$end 'ProfileGroup'
			$begin 'ProfileGroup'
				MajorVer=2023
				MinorVer=1
				Name='Solution - Sweep_9p3_9p5_Fine'
				$begin 'StartInfo'
					I(0, 'Interpolating HFSS Frequency Sweep, Solving Distributed - up to 2 frequencies in parallel')
					I(1, 'Time', '12/15/2026 18:39:43')
				$end 'StartInfo'
				$begin 'TotalInfo'
					I(1, 'Elapsed Time', '00:02:19')
				$end 'TotalInfo'
				GroupOptions=4
				TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'From 9.3GHz to 9.5GHz, 81 Frequencies\')', false, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.5GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:04')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #1\')', false, true)
					ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
					ProfileItem('Simulation Setup ', 8, 0, 7, 0, 837420, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 13, 0, 33, 0, 4325260, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 43, 0, 167, 0, 5578484, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.191e-02 and propagation constant is   1.639e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5578484, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.3GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:04')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #1\')', false, true)
					ProfileItem('Simulation Setup ', 8, 0, 8, 0, 837392, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 13, 0, 33, 0, 4324760, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'5 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 42, 0, 163, 0, 5514644, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.181e-02 and propagation constant is   1.585e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5514644, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 1, Frequency: 9.5GHz; Additional basis points are needed before the interpolation error can be computed.\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 2, Frequency: 9.3GHz; Additional basis points are needed before the interpolation error can be computed.\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Frequency: 9.4GHz has already been solved\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 3, Frequency: 9.4GHz; S Matrix Error =  30.590%\')', false, true)
				ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.45GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:08')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #2\')', false, true)
					ProfileItem(' ', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
					ProfileItem('Simulation Setup ', 7, 0, 8, 0, 837180, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 16, 0, 41, 0, 4329672, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 43, 0, 167, 0, 5715708, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.188e-02 and propagation constant is   1.626e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5715708, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				$begin 'ProfileGroup'
					MajorVer=2023
					MinorVer=1
					Name='Frequency - 9.35GHz'
					$begin 'StartInfo'
						I(0, 'LAPTOP-C1GU598F')
					$end 'StartInfo'
					$begin 'TotalInfo'
						I(0, 'Elapsed time : 00:01:08')
					$end 'TotalInfo'
					GroupOptions=0
					TaskDataOptions('CPU Time'=8, 'Real Time'=8)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Distributed Solve Group #2\')', false, true)
					ProfileItem('Simulation Setup ', 7, 0, 7, 0, 837180, 'I(2, 2, \'Tetrahedra\', 363980, false, 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('Matrix Assembly', 16, 0, 42, 0, 4324200, 'I(3, 2, \'Tetrahedra\', 363980, false, 2, \'WavePort_Feed_50ohm Triangles\', 367, false, 1, \'Disk\', \'1 Bytes\')', true, false)
					ProfileItem('Matrix Solve', 43, 0, 166, 0, 5687948, 'I(6, 1, \'Type\', \'DCS-L2\', 2, \'Cores\', 4, false, 2, \'Matrix size\', 2356995, false, 3, \'Matrix bandwidth\', 21.9609, \'%5.1f\', 3, \'Iterations\', 9, \'%5.1f\', 1, \'Disk\', \'0 Bytes\')', true, false)
					ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Port WavePort_Feed_50ohm supports an additional propagating and/or slowly decaying mode whose attenuation is   1.183e-02 and propagation constant is   1.599e+02\')', false, true)
					ProfileItem('Field Recovery', 0, 0, 0, 0, 5687948, 'I(2, 2, \'Excitations\', 1, false, 1, \'Disk\', \'2.39 KB\')', true, false)
				$end 'ProfileGroup'
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 4, Frequency: 9.45GHz; S Matrix Error =   0.244%\')', false, true)
				ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'Basis Element # 5, Frequency: 9.35GHz; Scattering matrix quantities converged; Passive within tolerance\')', false, true)
				ProfileItem('Data Transfer', 0, 0, 0, 0, 28888, 'I(1, 0, \'Frequency Group #2; Interpolating frequency sweep\')', true, true)
				ProfileFootnote('I(1, 0, \'Interpolating sweep converged and is passive\')', 0)
				ProfileFootnote('I(1, 0, \'HFSS: Distributed Interpolating sweep\')', 0)
			$end 'ProfileGroup'
		$end 'ProfileGroup'
		ProfileItem('', 0, 0, 0, 0, 0, 'I(1, 0, \'\')', false, true)
		$begin 'ProfileGroup'
			MajorVer=2023
			MinorVer=1
			Name='Simulation Summary'
			$begin 'StartInfo'
			$end 'StartInfo'
			$begin 'TotalInfo'
				I(0, ' ')
			$end 'TotalInfo'
			GroupOptions=0
			TaskDataOptions('CPU Time'=8, Memory=8, 'Real Time'=8)
			ProfileItem('Design Validation', 0, 0, 0, 0, 0, 'I(2, 1, \'Elapsed Time\', \'00:00:00\', 1, \'Total Memory\', \'146 MB\')', false, true)
			ProfileItem('Initial Meshing', 0, 0, 0, 0, 0, 'I(2, 1, \'Elapsed Time\', \'00:00:00\', 1, \'Total Memory\', \'0 Bytes\')', false, true)
			ProfileItem('Adaptive Meshing', 0, 0, 0, 0, 0, 'I(5, 1, \'Elapsed Time\', \'00:02:57\', 1, \'Average memory/process\', \'5.92 GB\', 1, \'Max memory/process\', \'5.92 GB\', 2, \'Total number of processes\', 1, false, 2, \'Total number of cores\', 8, false)', false, true)
			ProfileItem('Frequency Sweep', 0, 0, 0, 0, 0, 'I(5, 1, \'Elapsed Time\', \'00:06:02\', 1, \'Average memory/process\', \'5.44 GB\', 1, \'Max memory/process\', \'5.45 GB\', 2, \'Total number of processes\', 2, false, 2, \'Total number of cores\', 8, false)', false, true)
			ProfileFootnote('I(3, 2, \'Max solved tets\', 363980, false, 2, \'Max matrix size\', 2356995, false, 1, \'Matrix bandwidth\', \'22.0\')', 0)
		$end 'ProfileGroup'
		ProfileFootnote('I(2, 1, \'Stop Time\', \'12/15/2026 18:42:03\', 1, \'Status\', \'Normal Completion\')', 0)
	$end 'ProfileGroup'
$end 'Profile'
